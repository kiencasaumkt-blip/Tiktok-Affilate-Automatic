#!/usr/bin/env python3
"""Check the final package before posting — TikTok Shop Affiliate.

Validates a slot folder (local copy) has everything needed to POST:
  - Final file present — the HIGHEST version wins: scans final.mp4
    (version 1) and final_vNN.mp4 and checks the one with the largest
    NN (e.g. if final_v03.mp4 exists, v03 is checked, not v02/v01).
  - Technical specs via ffprobe: H.264, 1080x1920, 30fps CFR, yuv420p,
    BT.709 / SDR, video bitrate ~15 Mbps, faststart (moov before mdat),
    AAC-LC 44.1kHz stereo, 30-45s.
  - phieu-qc.md present AND records the FULL status phrase
    "ĐẠT — SẴN SÀNG ĐĂNG". A phiếu that says "CHƯA ĐẠT" or
    "KHÔNG ĐẠT" FAILS — the old substring check ("ĐẠT" in text)
    wrongly accepted "CHƯA ĐẠT" as ĐẠT, so the full phrase is
    required and the negative phrases are excluded FIRST.
  - SRT (ASR) file present.
  - script.md + script-tagged.md present.
  - SHA256 of the final recorded in phieu-qc.md matches the real file
    (when the QC file contains a sha256 hex string).

Complements (does not duplicate):
  - check-drive-folder.py (Drive skill): pre-Antigravity assets.
  - verify-final.py (Antigravity skill): export specs of the final alone.

Usage:
  python3 check-final-package.py /path/to/folder-slot/
  python3 check-final-package.py /path/to/folder-slot/ --qc phieu-qc.md

Exit code: 0 = PASS (ready to post), 1 = FAIL, 2 = input error.
"""

import argparse
import hashlib
import json
import re
import struct
import subprocess
import sys
from pathlib import Path

SHA256_RE = re.compile(r"\b[0-9a-f]{64}\b", re.I)
FINAL_V_RE = re.compile(r"^final_v(\d+)\.mp4$", re.I)
# Full QC status phrase (dash may be — – or -; spacing flexible).
QC_PASS_RE = re.compile(r"ĐẠT\s*[—–\-]\s*SẴN\s*SÀNG\s*ĐĂNG")
QC_FAIL_RE = re.compile(r"(CHƯA\s+ĐẠT|KHÔNG\s+ĐẠT|KHONG\s+DAT|CHUA\s+DAT)")
QC_ERROR_RE = re.compile(r"BÁO\s+LỖI|BAO\s+LOI")
HDR_TRANSFERS = {"smpte2084", "arib-std-b67", "smpte2084", "bt2020-10", "bt2020-12"}

# Video bitrate target ~15 Mbps (skill 2.1/3.1). FAIL outside this band.
VIDEO_BITRATE_MIN = 10_000_000
VIDEO_BITRATE_MAX = 20_000_000


def sha256_of(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def ffprobe(path):
    try:
        r = subprocess.run(["ffprobe", "-v", "error", "-show_streams", "-show_format",
                            "-of", "json", str(path)],
                           capture_output=True, text=True, timeout=60)
    except (OSError, subprocess.TimeoutExpired):
        return None
    if r.returncode != 0:
        return None
    try:
        return json.loads(r.stdout)
    except ValueError:
        return None


def fps_of(rate):
    try:
        num, den = rate.split("/")
        return float(num) / float(den) if float(den) else 0.0
    except (ValueError, ZeroDivisionError):
        return 0.0


def pick_latest_final(folder):
    """Return (path, version) of the highest final version in folder.

    final.mp4 counts as version 1; final_vNN.mp4 counts as version NN.
    Returns (None, 0) when no final file exists.
    """
    best = (None, 0)
    for p in folder.iterdir():
        if not p.is_file():
            continue
        if p.name.lower() == "final.mp4":
            ver = 1
        else:
            m = FINAL_V_RE.match(p.name)
            if not m:
                continue
            ver = int(m.group(1))
        if ver > best[1]:
            best = (p, ver)
    return best


def has_faststart(path):
    """True if the moov atom comes before mdat (faststart), False if
    mdat comes first, None if the box layout cannot be determined.

    Parses top-level box headers by SEEKING through the file (only
    headers are read, so a 60 MB file is scanned instantly) — the
    moov of a non-faststart file sits at the very END of the file,
    so reading just the first megabytes would miss it.
    """
    try:
        f = open(path, "rb")
    except OSError:
        return None
    with f:
        try:
            f.seek(0, 2)
            fsize = f.tell()
        except OSError:
            return None
        moov_pos = None
        mdat_pos = None
        pos = 0
        while pos + 8 <= fsize:
            try:
                f.seek(pos)
                header = f.read(8)
            except OSError:
                return None
            if len(header) < 8:
                break
            size = struct.unpack(">I", header[0:4])[0]
            box = header[4:8]
            hdr = 8
            if size == 1:
                ext = f.read(8)
                if len(ext) < 8:
                    break
                size = struct.unpack(">Q", ext)[0]
                hdr = 16
            elif size == 0:
                size = fsize - pos
            if size < hdr:
                break
            if box == b"moov" and moov_pos is None:
                moov_pos = pos
            elif box == b"mdat" and mdat_pos is None:
                mdat_pos = pos
            if moov_pos is not None and mdat_pos is not None:
                break
            pos += size
    if moov_pos is None or mdat_pos is None:
        return None
    return moov_pos < mdat_pos


def main():
    ap = argparse.ArgumentParser(description="Kiem tra goi final truoc khi dang TikTok.")
    ap.add_argument("folder", help="Duong dan folder slot (ban local)")
    ap.add_argument("--qc", default="phieu-qc.md", help="Ten file phieu QC (mac dinh phieu-qc.md)")
    args = ap.parse_args()

    folder = Path(args.folder)
    issues = []
    notes = []

    if not folder.is_dir():
        print(f"Loi: khong tim thay folder {folder}", file=sys.stderr)
        return 2

    print(f"===== KET QUA KIEM TRA GOI FINAL: {folder} =====")

    # 1. Final file — HIGHEST version wins (final_v03 > final_v02 > final).
    final, final_ver = pick_latest_final(folder)
    if final is None:
        issues.append("THIEU final.mp4 (hoac final_vNN.mp4) — chua co final de dang.")
        print("  [X] final.mp4: khong co")
    else:
        ver_label = "final.mp4 (ban dau)" if final_ver == 1 else f"final_v{final_ver:02d}.mp4"
        print(f"  [✓] Final: {final.name} ({final.stat().st_size:,} byte) — version CAO NHAT ({ver_label})")
        others = [p.name for p in folder.iterdir()
                  if p.is_file() and (p.name.lower() == "final.mp4" or FINAL_V_RE.match(p.name))
                  and p.name != final.name]
        if others:
            notes.append(f"Co nhieu ban final ({', '.join(sorted(others))}) — dang kiem tra ban MOI NHAT ({final.name}).")

    # 2. Technical specs.
    if final is not None:
        info = ffprobe(final)
        if info is None:
            issues.append(f"ffprobe khong doc duoc {final.name} — file khong phai video hop le.")
        else:
            streams = info.get("streams", [])
            video = next((s for s in streams if s.get("codec_type") == "video"), None)
            audio = next((s for s in streams if s.get("codec_type") == "audio"), None)
            if video is None:
                issues.append("Final khong co stream video.")
            else:
                if video.get("codec_name") != "h264":
                    issues.append(f"Video codec '{video.get('codec_name')}', yeu cau H.264.")
                if (video.get("width"), video.get("height")) != (1080, 1920):
                    issues.append(f"Do phan giai {video.get('width')}x{video.get('height')}, yeu cau 1080x1920.")
                avg = fps_of(video.get("avg_frame_rate", "0/0"))
                rfr = fps_of(video.get("r_frame_rate", "0/0"))
                if not (29.5 <= avg <= 30.5):
                    issues.append(f"FPS {avg:.2f}, yeu cau 30fps.")
                elif abs(avg - rfr) > 0.5:
                    issues.append(f"FPS khong phai CFR (avg {avg:.2f} != r {rfr:.2f}) — yeu cau CFR.")
                if video.get("pix_fmt") != "yuv420p":
                    issues.append(f"Pixel format '{video.get('pix_fmt')}', yeu cau yuv420p.")
                # BT.709 / SDR: fail only on an explicit different value;
                # missing colour tags -> NOTE (verify by eye).
                cs = video.get("color_space")
                ct = video.get("color_transfer")
                cp = video.get("color_primaries")
                if ct and ct.lower() in HDR_TRANSFERS:
                    issues.append(f"Color transfer '{ct}' la HDR — yeu cau SDR (BT.709).")
                else:
                    for tag, val in (("color_space", cs), ("color_transfer", ct), ("color_primaries", cp)):
                        if val and val.lower() != "bt709":
                            issues.append(f"{tag} '{val}', yeu cau BT.709.")
                    if not (cs or ct or cp):
                        notes.append("Khong co thong tin mau (color_space/transfer/primaries) trong file — khong xac minh duoc BT.709 bang script, kiem tra bang mat.")
                # Video bitrate ~15 Mbps (stream bit_rate, else format
                # bit_rate minus audio bit_rate).
                vbr = int(video.get("bit_rate", 0) or 0)
                if not vbr:
                    try:
                        fbr = int(info.get("format", {}).get("bit_rate", 0) or 0)
                    except ValueError:
                        fbr = 0
                    abr0 = int(audio.get("bit_rate", 0) or 0) if audio else 0
                    vbr = fbr - abr0 if fbr > abr0 else 0
                if vbr:
                    if not (VIDEO_BITRATE_MIN <= vbr <= VIDEO_BITRATE_MAX):
                        issues.append(f"Video bitrate {vbr / 1_000_000:.1f} Mbps, yeu cau ~15 Mbps (10–20 Mbps).")
                    else:
                        print(f"  [✓] Video bitrate: {vbr / 1_000_000:.1f} Mbps (~15 Mbps).")
                else:
                    notes.append("Khong doc duoc video bitrate — khong xac minh duoc ~15 Mbps bang script, kiem tra bang mat.")
            if audio is None:
                issues.append("Final khong co stream audio — video phai co giong doc Voice Studio.")
            else:
                if audio.get("codec_name") != "aac":
                    issues.append(f"Audio codec '{audio.get('codec_name')}', yeu cau AAC-LC.")
                if str(audio.get("sample_rate")) != "44100":
                    issues.append(f"Audio sample rate {audio.get('sample_rate')}Hz, yeu cau 44100Hz.")
                if audio.get("channels") != 2:
                    issues.append(f"Audio {audio.get('channels')} kenh, yeu cau stereo (2 kenh).")
                abr = int(audio.get("bit_rate", 0) or 0)
                if abr and abr < 192_000:
                    notes.append(f"Audio bitrate {abr / 1000:.0f} kbps duoi muc tieu 192–200 kbps — NOTE (khong phai FAIL) khi voice ro va ASR day du.")
            try:
                dur = float(info.get("format", {}).get("duration", 0) or 0)
            except ValueError:
                dur = 0
            if not (30 <= dur <= 45):
                issues.append(f"Thoi luong {dur:.1f}s, yeu cau 30–45s.")
            else:
                print(f"  [✓] Thong so ky thuat: H.264 1080x1920 30fps, AAC 44.1kHz stereo, {dur:.1f}s.")
            # faststart: moov must come before mdat.
            fs = has_faststart(final)
            if fs is True:
                print("  [✓] Faststart: moov truoc mdat.")
            elif fs is False:
                issues.append("Final KHONG faststart (mdat truoc moov) — yeu cau faststart (xuat lai voi +faststart).")
            else:
                notes.append("Khong xac dinh duoc faststart tu cau truc file — kiem tra bang mat (ffprobe -v trace hoac xuat lai voi +faststart).")

    # 3. QC report — present AND records the FULL status phrase.
    qc_path = folder / args.qc
    qc_text = ""
    if not qc_path.is_file():
        issues.append(f"THIEU phieu QC ({args.qc}) — chua co phieu QC thi khong dang.")
        print(f"  [X] Phieu QC ({args.qc}): khong co")
    else:
        qc_text = qc_path.read_text(encoding="utf-8", errors="ignore")
        upper = qc_text.upper()
        # IMPORTANT: exclude the negative phrases FIRST — a plain
        # substring check for "ĐẠT" wrongly accepts "CHƯA ĐẠT".
        if QC_ERROR_RE.search(upper):
            issues.append("Phieu QC ghi trang thai BAO LOI — video het luot fix, khong dang.")
        elif QC_FAIL_RE.search(upper):
            issues.append("Phieu QC ghi CHƯA ĐẠT / KHÔNG ĐẠT — video chua qua QC, khong dang.")
        elif QC_PASS_RE.search(upper):
            print("  [✓] Phieu QC: co, trang thai ĐẠT — SẴN SÀNG ĐĂNG.")
        else:
            issues.append("Phieu QC khong ghi ro cum trang thai ĐẠT — SẴN SÀNG ĐĂNG — khong xac dinh duoc video da qua QC chua, khong dang.")
        # SHA256 cross-check.
        if final is not None:
            real_sha = sha256_of(final)
            recorded = SHA256_RE.findall(qc_text)
            if not recorded:
                notes.append("Phieu QC khong ghi SHA256 cua final — ghi SHA256 vao phieu QC de doi chieu khi dang.")
            elif real_sha.lower() not in [s.lower() for s in recorded]:
                issues.append("SHA256 trong phieu QC KHONG KHOP file final that — file final co the la ban khac (ban cu / ban chua fix). Kiem tra lai.")
            else:
                print(f"  [✓] SHA256 trong phieu QC khop file final ({real_sha[:12]}...).")

    # 4. SRT + bang dong bo + scripts.
    if (folder / "final.srt").is_file():
        print("  [✓] SRT (ASR): final.srt")
    else:
        srts = [f for f in folder.iterdir() if f.is_file() and f.suffix.lower() == ".srt"]
        if srts:
            issues.append(f"THIEU final.srt — co file .srt ten khac ({', '.join(f.name for f in srts)}) — doi ten thanh final.srt, khong dang.")
        else:
            issues.append("THIEU file SRT (final.srt) — chua co bang chung dong bo A/V, khong dang.")
    if (folder / "bang-dong-bo.md").is_file():
        print("  [✓] Bang dong bo: bang-dong-bo.md")
    else:
        issues.append("THIEU bang-dong-bo.md — chua co bang doi chieu tung cau thoai voi khung hinh (cong 5 Final-QC), khong dang.")
    for name in ("script.md", "script-tagged.md"):
        if not (folder / name).is_file():
            issues.append(f"THIEU {name} — khong co kich ban de doi chieu khi QC/dang.")
    if (folder / "script.md").is_file() and (folder / "script-tagged.md").is_file():
        print("  [✓] Kich ban: script.md + script-tagged.md.")

    for n in notes:
        print(f"  [!] NOTE: {n}")
    if issues:
        for msg in issues:
            print(f"  [X] {msg}")
        print(f"=> KET LUAN: FAIL ({len(issues)} loi) — KHONG DANG. Sua/xac minh lai truoc.")
        return 1
    print("=> KET LUAN: PASS — goi final du, QC DAT, san sang dang TikTok.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

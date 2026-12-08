#!/usr/bin/env python3
"""check-final-qc.py — Kiem tra tu dong phuc vu Final-QC v4.1
(TikTok Shop Affiliate).

Kiem tra 2 thu truoc khi QC thu cong:
  1. File final dat chuan ky thuat khong (do phan giai, fps, codec,
     bitrate video 12-18 Mbps, audio bitrate, thoi luong 30-45s,
     faststart, file <= 128 MB).
  2. Phieu QC (phieu-qc.md) co khong va co ghi dung trang thai
     "DAT — SAN SANG DANG" khong.

Chong nhan nham "CHUA DAT" thanh DAT:
  Script loai tru cac cum phu dinh (CHUA DAT, KHONG DAT, BAO LOI)
  TRUOC, roi moi kiem tra cum day du "DAT — SAN SANG DANG".
  KHONG BAO GIO kiem tra bang substring "DAT" roi — vi "DAT" xuat
  hien trong ca "CHUA DAT".

Cach dung:
  python3 check-final-qc.py /duong/dan/den/folder-slot/
  python3 check-final-qc.py /duong/dan/den/folder-slot/ --qc phieu-qc.md
  python3 check-final-qc.py /duong/dan/den/final.mp4 --qc /duong/dan/den/phieu-qc.md

Ket qua: in PASS / NOTE / FAIL cho tung hang muc va ket luan chung.
Thoat ma 0 = PASS, 1 = FAIL, 2 = loi dau vao.

Luu y: script PASS KHONG co nghia la dat QC day du — script chi
kiem tra thong so ky thuat + su ton tai cua phieu QC/SRT/kich
ban/SHA256. Script KHONG kiem tra LUFS / true peak, CFR day du,
text preset (Stroke + Shadow), LUT, nhan vat co dinh, dong bo
giong-hinh. Van phai QC thu cong du 6 cong Final-QC (SKILL.md).

Yeu cau: may da cai ffprobe (thuoc bo FFmpeg). Neu khong co
ffprobe, script bao ro yeu cau cai FFmpeg va dung — khong doan
thong so ky thuat khi khong do duoc.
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
# Cum trang thai QC day du (gach ngang co the la — – hoac -; khoang trang linh hoat).
# Chap nhan ca ban co dau va ban khong dau (DAT - SAN SANG DANG).
QC_PASS_RE = re.compile(r"(ĐẠT\s*[—–\-]\s*SẴN\s*SÀNG\s*ĐĂNG|DAT\s*[—–\-]\s*SAN\s*SANG\s*DANG)")
# Cac cum phu dinh — phai loai tru TRUOC khi kiem tra cum DAT.
QC_FAIL_RE = re.compile(r"(CHƯA\s+ĐẠT|KHÔNG\s+ĐẠT|CHUA\s+DAT|KHONG\s+DAT)")
QC_ERROR_RE = re.compile(r"BÁO\s+LỖI|BAO\s+LOI")
HDR_TRANSFERS = {"smpte2084", "arib-std-b67", "bt2020-10", "bt2020-12"}

# Chuan ky thuat final (SKILL.md muc 1.3).
VIDEO_BITRATE_MIN = 12_000_000   # 12 Mbps
VIDEO_BITRATE_MAX = 18_000_000   # 18 Mbps (15 Mbps +-20%)
AUDIO_BITRATE_MIN = 192_000
AUDIO_BITRATE_MAX = 200_000
DURATION_MIN = 30.0
DURATION_MAX = 45.0
MAX_FILE_SIZE = 128 * 1024 * 1024  # 128 MB


def sha256_of(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def ffprobe(path):
    """Chay ffprobe, tra ve dict JSON. Tra ve None neu loi.
    Neu khong tim thay ffprobe thi nem FileNotFoundError de bao ro."""
    r = subprocess.run(["ffprobe", "-v", "error", "-show_streams",
                        "-show_format", "-of", "json", str(path)],
                       capture_output=True, text=True, timeout=60)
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
    """Tra ve (path, version) cua final version CAO NHAT trong folder.
    final.mp4 tinh la v01; final_vNN.mp4 tinh la vNN.
    Tra ve (None, 0) khi khong co file final."""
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
    """True neu moov truoc mdat (faststart), False neu mdat truoc moov,
    None neu khong xac dinh duoc cau truc box.
    Chi doc header cac box (seek), khong doc het file."""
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
    ap = argparse.ArgumentParser(
        description="Kiem tra file final + phieu QC phuc vu Final-QC v4.1.")
    ap.add_argument("target", help="Duong dan folder slot hoac file final.mp4")
    ap.add_argument("--qc", default="phieu-qc.md",
                    help="Ten file phieu QC (mac dinh phieu-qc.md) "
                         "hoac duong dan day du khi target la file final")
    args = ap.parse_args()

    target = Path(args.target)
    issues = []
    notes = []

    # --- Xac dinh folder slot, file final, file phieu QC ---
    if target.is_file():
        final = target
        folder = target.parent
        qc_path = Path(args.qc) if Path(args.qc).is_absolute() else folder / args.qc
        final_ver = 1
        m = FINAL_V_RE.match(final.name)
        if m:
            final_ver = int(m.group(1))
    elif target.is_dir():
        folder = target
        final, final_ver = pick_latest_final(folder)
        qc_path = folder / args.qc
    else:
        print(f"Loi: khong tim thay {target}", file=sys.stderr)
        return 2

    print(f"===== KET QUA KIEM TRA FINAL-QC: {folder} =====")

    # --- 1. File final (version CAO NHAT thang) ---
    if final is None:
        issues.append("THIEU final.mp4 (hoac final_vNN.mp4) — chua co final de QC.")
        print("  [X] final.mp4: khong co")
    else:
        ver_label = "final.mp4 (v01 — ban dau)" if final_ver == 1 else f"final_v{final_ver:02d}.mp4 (v{final_ver:02d})"
        print(f"  [✓] Final: {final.name} ({final.stat().st_size:,} byte) — version CAO NHAT ({ver_label})")
        others = [p.name for p in folder.iterdir()
                  if p.is_file() and (p.name.lower() == "final.mp4" or FINAL_V_RE.match(p.name))
                  and p.name != final.name]
        if others:
            notes.append(f"Co nhieu ban final ({', '.join(sorted(others))}) — dang kiem tra ban MOI NHAT ({final.name}).")
        if final.stat().st_size > MAX_FILE_SIZE:
            issues.append(f"File final {final.stat().st_size / 1_000_000:.1f} MB, vuot gioi han 128 MB — lam ban dang rieng final-dang-vXX.mp4 (SKILL.md muc 7.4).")
        else:
            print(f"  [✓] Kich thuoc file: {final.stat().st_size / 1_000_000:.1f} MB (<= 128 MB).")

    # --- 2. Thong so ky thuat (ffprobe) ---
    if final is not None:
        try:
            info = ffprobe(final)
        except FileNotFoundError:
            print("  [X] FAIL: khong tim thay ffprobe. Hay cai FFmpeg (ffprobe di kem).", file=sys.stderr)
            print("=> KET LUAN: FAIL — thieu ffprobe, khong do duoc thong so ky thuat.")
            return 1
        except subprocess.TimeoutExpired:
            issues.append("ffprobe chay qua lau (timeout 60s) — file co the bi loi.")
            info = None
        if info is None and not issues:
            issues.append(f"ffprobe khong doc duoc {final.name} — file khong phai video hop le.")
        elif info is not None:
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
                    issues.append(f"FPS khong phai CFR (avg {avg:.2f} != r {rfr:.2f}) — yeu cau CFR. Neu nghi VFR, kiem tra timestamp tung frame.")
                if video.get("pix_fmt") != "yuv420p":
                    issues.append(f"Pixel format '{video.get('pix_fmt')}', yeu cau yuv420p.")
                # BT.709 / SDR: FAIL neu co gia tri khac ro rang; thieu tag -> NOTE.
                cs = video.get("color_space")
                ct = video.get("color_transfer")
                cp = video.get("color_primaries")
                if ct and ct.lower() in HDR_TRANSFERS:
                    issues.append(f"Color transfer '{ct}' la HDR — yeu cau SDR (BT.709).")
                else:
                    for tag, val in (("color_space", cs), ("color_transfer", ct), ("color_primaries", cp)):
                        if val and val.lower() not in ("bt709", "unknown", "unspecified"):
                            issues.append(f"{tag} '{val}', yeu cau BT.709.")
                    if not (cs or ct or cp) or all(
                            (v or "").lower() in ("", "unknown", "unspecified")
                            for v in (cs, ct, cp)):
                        notes.append("Khong co thong tin mau day du (color_space/transfer/primaries thieu hoac 'unknown') trong file — khong xac minh duoc BT.709 bang script, kiem tra bang mat.")
                # Bitrate video: CHI dung bitrate cua TRACK VIDEO.
                vbr = int(video.get("bit_rate", 0) or 0)
                if not vbr:
                    # Fallback: tong bitrate tru audio bitrate (chi khi track khong co bit_rate).
                    try:
                        fbr = int(info.get("format", {}).get("bit_rate", 0) or 0)
                    except ValueError:
                        fbr = 0
                    abr0 = int(audio.get("bit_rate", 0) or 0) if audio else 0
                    vbr = fbr - abr0 if fbr > abr0 else 0
                if vbr:
                    if not (VIDEO_BITRATE_MIN <= vbr <= VIDEO_BITRATE_MAX):
                        issues.append(f"Video bitrate {vbr / 1_000_000:.1f} Mbps, yeu cau ~15 Mbps (cua so chap nhan 12-18 Mbps).")
                    else:
                        print(f"  [✓] Video bitrate: {vbr / 1_000_000:.1f} Mbps (~15 Mbps, trong 12-18).")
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
                if abr:
                    if abr < AUDIO_BITRATE_MIN:
                        notes.append(f"Audio bitrate {abr / 1000:.1f} kbps duoi muc tieu 192-200 kbps — NOTE (khong phai FAIL) khi voice ro va ASR day du.")
                    elif abr > AUDIO_BITRATE_MAX:
                        notes.append(f"Audio bitrate {abr / 1000:.1f} kbps TREN muc tieu 192-200 kbps — NOTE: kiem tra lai render, co the render sai thong so.")
                    else:
                        print(f"  [✓] Audio bitrate: {abr / 1000:.0f} kbps (192-200).")
            try:
                dur = float(info.get("format", {}).get("duration", 0) or 0)
            except ValueError:
                dur = 0
            if not (DURATION_MIN <= dur <= DURATION_MAX):
                issues.append(f"Thoi luong {dur:.1f}s, yeu cau 30-45s.")
            else:
                print(f"  [✓] Thong so ky thuat: H.264 1080x1920 30fps, AAC 44.1kHz stereo, {dur:.1f}s.")
            # faststart: moov phai truoc mdat.
            fs = has_faststart(final)
            if fs is True:
                print("  [✓] Faststart: moov truoc mdat.")
            elif fs is False:
                issues.append("Final KHONG faststart (mdat truoc moov) — yeu cau faststart (xuat lai voi +faststart).")
            else:
                notes.append("Khong xac dinh duoc faststart tu cau truc file — kiem tra bang mat (ffprobe -v trace hoac xuat lai voi +faststart).")
            # decode khong loi.
            try:
                dec = subprocess.run(["ffmpeg", "-v", "error", "-xerror", "-i",
                                      str(final), "-f", "null", "-"],
                                     capture_output=True, text=True, timeout=120)
                if dec.returncode != 0:
                    issues.append(f"Decode loi: {dec.stderr.strip()[:200]}")
            except FileNotFoundError:
                notes.append("Khong tim thay ffmpeg — bo qua kiem tra decode, kiem tra bang mat.")
            except subprocess.TimeoutExpired:
                issues.append("Kiem tra decode qua lau (timeout 120s).")

    # --- 3. Phieu QC — co va ghi dung cum trang thai DAT ---
    qc_text = ""
    if not qc_path.is_file():
        issues.append(f"THIEU phieu QC ({qc_path.name}) — chua co phieu QC thi khong DAT.")
        print(f"  [X] Phieu QC ({qc_path.name}): khong co")
    else:
        qc_text = qc_path.read_text(encoding="utf-8", errors="ignore")
        upper = qc_text.upper()
        # QUAN TRONG: loai tru cum phu dinh TRUOC — kiem tra substring
        # "DAT" roi se nhan nham "CHUA DAT" thanh DAT.
        if QC_ERROR_RE.search(upper):
            issues.append("Phieu QC ghi trang thai BAO LOI — video het luot fix, khong dang.")
        elif QC_FAIL_RE.search(upper):
            issues.append("Phieu QC ghi CHUA DAT / KHONG DAT — video chua qua QC, khong dang.")
        elif QC_PASS_RE.search(upper):
            print("  [✓] Phieu QC: co, trang thai DAT — SAN SANG DANG.")
        else:
            issues.append("Phieu QC khong ghi ro cum trang thai DAT — SAN SANG DANG — khong xac dinh duoc video da qua QC chua, khong dang.")
        # SHA256 doi chieu.
        if final is not None:
            real_sha = sha256_of(final)
            recorded = SHA256_RE.findall(qc_text)
            if not recorded:
                notes.append("Phieu QC khong ghi SHA256 cua final — ghi SHA256 vao phieu QC de doi chieu khi dang.")
            elif real_sha.lower() not in [s.lower() for s in recorded]:
                issues.append("SHA256 trong phieu QC KHONG KHOP file final that — file final co the la ban khac (ban cu / ban chua fix). Kiem tra lai.")
            else:
                print(f"  [✓] SHA256 trong phieu QC khop file final ({real_sha[:12]}...).")

    # --- 4. SRT + kich ban ---
    srts = [f for f in folder.iterdir() if f.is_file() and f.suffix.lower() == ".srt"]
    if srts:
        print(f"  [✓] SRT (ASR): {', '.join(f.name for f in srts)}")
    else:
        issues.append("THIEU file SRT (ASR) — chua co bang chung dong bo A/V, khong dang.")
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
        print(f"=> KET LUAN: FAIL ({len(issues)} loi) — KHONG DAT QC. Sua/xac minh lai truoc.")
        return 1
    if notes:
        print("=> KET LUAN: PASS voi ghi chu — du dieu kien chuyen sang QC thu cong.")
        print("   (Script PASS KHONG co nghia la dat QC day du — van phai QC thu cong du 6 cong.)")
    else:
        print("=> KET LUAN: PASS — du dieu kien chuyen sang QC thu cong.")
        print("   (Script PASS KHONG co nghia la dat QC day du — van phai QC thu cong du 6 cong.)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

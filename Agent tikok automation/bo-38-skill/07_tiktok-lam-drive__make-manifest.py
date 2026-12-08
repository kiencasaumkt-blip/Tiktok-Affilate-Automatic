#!/usr/bin/env python3
"""Generate a manifest from real files on disk — TikTok Shop Affiliate.

Reads the actual files in a slot folder (or its canh-tram/ subfolder) and
writes a manifest with REAL verified data: file name, size (bytes), SHA256,
duration, FPS and resolution (via ffprobe). Technical fields that need a
human (job ID, credit, flags, tram source, usage rights) are left as
placeholders to fill in afterwards.

Usage:
  python3 make-manifest.py /path/to/folder-slot/ --type flow [--out manifest-flow.md]
  python3 make-manifest.py /path/to/folder-slot/canh-tram/ --type tram [--out manifest-tram.md]

With --type flow, the script looks for flow-canh-C*.mp4 in the folder and
lists ONLY the newest version of each scene (v02 replaces v01 — an old,
rejected version never appears in the manifest, SKILL.md 3.2).
With --type tram, it looks for tram-*.mp4 in the folder.
Without --out, the manifest is printed to stdout only (nothing is written).

Requires: ffprobe (ffmpeg) for duration/FPS/resolution; without it, those
fields are marked "chua xac minh" and the script still writes size + SHA256.

Exit code: 0 = OK, 1 = no matching files, 2 = input error.
"""

import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

FLOW_RE = re.compile(r"^flow-canh-C(\d+)-v(\d+)\.mp4$", re.I)
TRAM_RE = re.compile(r"^tram-(\d+)\.mp4$", re.I)


def sha256_of(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def probe(path):
    """Return (codec, width, height, fps, duration) or None if ffprobe is missing/fails."""
    if not shutil.which("ffprobe"):
        return None
    cmd = ["ffprobe", "-v", "quiet", "-print_format", "json",
           "-show_streams", "-show_format", str(path)]
    try:
        out = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
    except (OSError, subprocess.TimeoutExpired):
        return None
    if out.returncode != 0:
        return None
    try:
        data = json.loads(out.stdout)
    except ValueError:
        return None
    video = next((s for s in data.get("streams", []) if s.get("codec_type") == "video"), None)
    if video is None:
        return None
    fps = None
    try:
        num, den = video.get("avg_frame_rate", "0/0").split("/")
        if int(den):
            fps = int(num) / int(den)
    except (ValueError, ZeroDivisionError):
        pass
    duration = None
    try:
        duration = float(data.get("format", {}).get("duration") or 0)
    except ValueError:
        pass
    return (video.get("codec_name"), video.get("width"), video.get("height"), fps, duration)


def collect(folder, pattern_re):
    """Return sorted list of (key, filename, path) matching the pattern.

    For Flow clips (pattern with a version group), only the NEWEST version
    of each scene is kept — an old, rejected version (e.g. C1-v01) must not
    appear in the manifest once C1-v02 exists (SKILL.md 3.2: only keep the
    approved version). Tram clips have no versions, so all are kept.
    """
    found = {}
    for f in sorted(folder.iterdir()):
        if not f.is_file():
            continue
        m = pattern_re.match(f.name)
        if not m:
            continue
        key = int(m.group(1))
        ver = int(m.group(2)) if m.lastindex and m.lastindex >= 2 else 0
        prev = found.get(key)
        if prev is None or ver > prev[0]:
            found[key] = (ver, f.name, f)
    return [(key, name, path) for key, (ver, name, path) in sorted(found.items())]


def build_flow_manifest(folder, clips):
    lines = []
    lines.append("# Manifest Flow")
    lines.append("")
    lines.append("| Muc | Noi dung |")
    lines.append("|---|---|")
    lines.append("| Tai khoan Flow | [DIEN TAY: Tai khoan Ultra 1 / Tai khoan Ultra 2] |")
    lines.append("| Link project Flow | [DIEN TAY: link project] |")
    lines.append("| Credit truoc / sau | [DIEN TAY: so credit truoc -> sau (da dung bao nhieu)] |")
    lines.append("| Ngay / gio | [DIEN TAY: ngay san xuat, gio bat dau - ket thuc] |")
    lines.append("")
    lines.append("## Clip")
    lines.append("")
    lines.append("| Canh | File | Thoi luong | Do phan giai | FPS | Kich thuoc (byte) | SHA256 | Co |")
    lines.append("|---|---|---|---|---|---|---|---|")
    total = 0.0
    for key, name, path in clips:
        size = os.path.getsize(path)
        sha = sha256_of(path)
        info = probe(path)
        if info:
            codec, w, h, fps, dur = info
            total += dur or 0
            dur_s = f"{dur:.2f}s" if dur is not None else "?"
            res = f"{w}x{h}" if w and h else "?"
            fps_s = f"{fps:.0f}" if fps is not None else "?"
        else:
            dur_s, res, fps_s = "chua xac minh", "chua xac minh", "chua xac minh"
        lines.append(f"| C{key} | {name} | {dur_s} | {res} | {fps_s} | {size:,} | {sha} | |")
    lines.append("")
    lines.append(f"**Tong thoi luong: {total:.2f}s** (ghi T/R/A du kien: T = tong timeline, R = giay footage that, A = giay AI — chi ghi nhan, khong fail/block vi ty le).")
    lines.append("")
    lines.append("## Co (dien tay neu co)")
    lines.append("- Vi du: C3: nhan cong thua — QC soi ky. C5: doi sang anh neo phu do anh chinh bi chan.")
    return "\n".join(lines) + "\n"


def build_tram_manifest(folder, clips):
    lines = []
    lines.append("# Manifest Tram")
    lines.append("")
    lines.append("| File | Nguon (link) | Canh | Doan dung duoc | Quyen su dung |")
    lines.append("|---|---|---|---|---|")
    for key, name, path in clips:
        size = os.path.getsize(path)
        sha = sha256_of(path)
        info = probe(path)
        dur_s = f"{info[4]:.2f}s" if info and info[4] is not None else "chua xac minh"
        lines.append(f"| {name} | [DIEN TAY: link nguon] | [DIEN TAY: canh nao] | [DIEN TAY: tu giay nao toi giay nao] | [DIEN TAY: dung duoc / REFERENCE_ONLY + ly do] |")
        lines.append(f"<!-- {name}: {size:,} byte, SHA256 {sha}, thoi luong {dur_s} -->")
    if not clips:
        lines.append("| (khong co clip tram) | — | — | — | 0 clip tram dung duoc |")
    lines.append("")
    lines.append("**T/R/A du kien:** [DIEN TAY: T = tong timeline, R = giay footage that, A = giay AI — chi ghi nhan].")
    lines.append("")
    lines.append("## Clip that da xac minh (tai su dung — dien tay neu co)")
    lines.append("- Vi du: clip that tu video truoc (cung san pham, dung SKU, da xac minh quyen).")
    return "\n".join(lines) + "\n"


def main():
    ap = argparse.ArgumentParser(description="Tao manifest-flow.md / manifest-tram.md tu file that tren may.")
    ap.add_argument("folder", help="Folder chua clip (folder slot cho --type flow, subfolder canh-tram cho --type tram)")
    ap.add_argument("--type", choices=["flow", "tram"], required=True,
                    help="Loai manifest: flow (clip Flow) hoac tram (canh tram)")
    ap.add_argument("--out", default=None, help="File .md luu manifest (mac dinh: chi in ra man hinh)")
    args = ap.parse_args()

    folder = Path(args.folder)
    if not folder.is_dir():
        print(f"Loi: khong tim thay folder {folder}", file=sys.stderr)
        return 2

    pattern = FLOW_RE if args.type == "flow" else TRAM_RE
    clips = collect(folder, pattern)
    if not clips and args.type == "flow":
        print(f"Loi: khong tim thay clip Flow (flow-canh-C*-v*.mp4) trong {folder}", file=sys.stderr)
        return 1

    text = build_flow_manifest(folder, clips) if args.type == "flow" else build_tram_manifest(folder, clips)
    print(text)
    if args.out:
        with open(args.out, "w", encoding="utf-8") as f:
            f.write(text)
        print(f"(Da luu vao {args.out} — dien them cac muc [DIEN TAY] truoc khi upload len Drive.)", file=sys.stderr)
    else:
        print("(Dung --out <file.md> de luu manifest vao file.)", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())

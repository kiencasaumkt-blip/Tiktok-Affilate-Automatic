#!/usr/bin/env python3
"""Check downloaded Flow clips — TikTok Shop Affiliate video production.

Verifies a folder of downloaded Flow clips against the rules in SKILL.md:
  - File naming: flow-canh-C[N]-v[NN].mp4
  - Every scene present (C1..C<N>, default 8)
  - Each clip: H.264, 1080x1920, duration within tolerance of the scaffold
  - Total duration 30-45s (default)
  - Prints SHA256 + size for each clip (for manifest-flow.md)

Usage:
  python3 check-flow-clips.py /path/to/flow-clips/
  python3 check-flow-clips.py /path/to/flow-clips/ --scenes 8 --min-duration 30 --max-duration 45
  python3 check-flow-clips.py /path/to/flow-clips/ --expected-durations "3,5,6,6,5,5,5,5"

Per-scene durations are checked by DEFAULT against the standard scaffold
"3,5,6,6,5,5,5,5" (C1 3s, C2 5s, C3-C4 6s, C5-C8 5s — SKILL.md 5.2).
Pass a different --expected-durations if the real voice differs from the
scaffold, or --expected-durations "" to skip the per-scene check.

Requires: ffprobe (ffmpeg) and sha256sum (standard on Linux/macOS).

Exit code: 0 = PASS, 1 = FAIL, 2 = tool/file error.
"""

import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys

NAME_RE = re.compile(r"^flow-canh-C(\d+)-v(\d+)\.mp4$", re.I)
EXPECTED_WIDTH = 1080   # video doc 9:16: rong 1080, cao 1920
EXPECTED_HEIGHT = 1920
EXPECTED_CODEC = "h264"


def run_ffprobe(path):
    """Return dict with codec, width, height, fps, duration — or None on error."""
    cmd = [
        "ffprobe", "-v", "quiet", "-print_format", "json",
        "-show_streams", "-show_format", path,
    ]
    try:
        out = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
    except (OSError, subprocess.TimeoutExpired) as e:
        return {"error": str(e)}
    if out.returncode != 0:
        return {"error": out.stderr.strip() or "ffprobe failed"}
    try:
        data = json.loads(out.stdout)
    except ValueError:
        return {"error": "ffprobe output is not JSON"}
    video = None
    for s in data.get("streams", []):
        if s.get("codec_type") == "video":
            video = s
            break
    if video is None:
        return {"error": "no video stream"}
    fps = None
    rate = video.get("avg_frame_rate", "0/0")
    try:
        num, den = rate.split("/")
        if int(den):
            fps = int(num) / int(den)
    except (ValueError, ZeroDivisionError):
        fps = None
    duration = None
    try:
        duration = float(data.get("format", {}).get("duration") or video.get("duration") or 0)
    except ValueError:
        duration = None
    return {
        "codec": video.get("codec_name"),
        "width": video.get("width"),
        "height": video.get("height"),
        "fps": fps,
        "duration": duration,
    }


def sha256_of(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    ap = argparse.ArgumentParser(description="Kiem tra clip Flow da tai ve.")
    ap.add_argument("folder", help="Folder chua clip Flow (flow-canh-C*-v*.mp4)")
    ap.add_argument("--scenes", type=int, default=8, help="So canh mong doi (mac dinh 8)")
    ap.add_argument("--min-duration", type=float, default=30, help="Tong thoi luong toi thieu (giay). Mac dinh 30.")
    ap.add_argument("--max-duration", type=float, default=45, help="Tong thoi luong toi da (giay). Mac dinh 45.")
    ap.add_argument("--expected-durations", default="3,5,6,6,5,5,5,5",
                    help='Thoi luong mong doi tung canh, cach nhau bang dau phay. Mac dinh: "3,5,6,6,5,5,5,5" theo scaffold chuan (SKILL.md 5.2). Truyen "" de tat kiem tra thoi luong tung canh.')
    ap.add_argument("--tolerance", type=float, default=0.5,
                    help="Sai so thoi luong cho phep moi canh (giay). Mac dinh 0.5.")
    args = ap.parse_args()

    if not shutil.which("ffprobe"):
        print("Loi: khong tim thay ffprobe (can cai ffmpeg).", file=sys.stderr)
        return 2
    if not os.path.isdir(args.folder):
        print(f"Loi: khong tim thay folder {args.folder}", file=sys.stderr)
        return 2

    expected = []
    if args.expected_durations:
        try:
            expected = [float(x) for x in args.expected_durations.split(",")]
        except ValueError:
            print("Loi: --expected-durations phai la cac so cach nhau bang dau phay.", file=sys.stderr)
            return 2

    files = sorted(os.listdir(args.folder))
    clips = {}   # scene number -> (filename, path)
    issues = []
    warnings = []

    for fn in files:
        if not fn.lower().endswith(".mp4"):
            continue
        m = NAME_RE.match(fn)
        if not m:
            warnings.append(f"File khong dung quy uoc ten (flow-canh-C[N]-v[NN].mp4): {fn}")
            continue
        scene = int(m.group(1))
        # Keep the highest version if several versions exist.
        if scene in clips:
            prev_ver = int(NAME_RE.match(clips[scene][0]).group(2))
            if int(m.group(2)) <= prev_ver:
                warnings.append(f"Ban cu hon ton tai: {fn} (da co {clips[scene][0]} — chi giu ban da duyet).")
                continue
            warnings.append(f"Nhieu phien ban cho canh C{scene}: {clips[scene][0]} va {fn} — dung ban moi nhat, xoa ban cu.")
        clips[scene] = (fn, os.path.join(args.folder, fn))

    # Missing scenes.
    for n in range(1, args.scenes + 1):
        if n not in clips:
            issues.append(f"THIEU canh C{n} — khong co file flow-canh-C{n}-v*.mp4.")

    total = 0.0
    print(f"===== KET QUA KIEM TRA: {args.folder} =====")
    for n in sorted(clips):
        fn, path = clips[n]
        size = os.path.getsize(path)
        sha = sha256_of(path)
        info = run_ffprobe(path)
        print(f"\n  C{n}: {fn} ({size:,} bytes, SHA256 {sha[:16]}...)")
        if "error" in info:
            issues.append(f"C{n}: khong doc duoc video ({info['error']}).")
            continue
        print(f"      codec={info['codec']} {info['width']}x{info['height']} "
              f"fps={info['fps'] if info['fps'] is not None else '?'} "
              f"duration={info['duration']:.2f}s" if info['duration'] is not None else "duration=?")
        if info["codec"] != EXPECTED_CODEC:
            issues.append(f"C{n}: codec {info['codec']} (mong doi {EXPECTED_CODEC}).")
        if info["width"] != EXPECTED_WIDTH or info["height"] != EXPECTED_HEIGHT:
            issues.append(f"C{n}: kich thuoc {info['width']}x{info['height']} (mong doi {EXPECTED_WIDTH}x{EXPECTED_HEIGHT}).")
        if info["duration"] is not None:
            total += info["duration"]
            if n - 1 < len(expected):
                exp = expected[n - 1]
                if abs(info["duration"] - exp) > args.tolerance:
                    warnings.append(f"C{n}: thoi luong {info['duration']:.2f}s (mong doi {exp}s, sai so {args.tolerance}s).")
        if info["fps"] is not None and info["fps"] not in (24.0, 25.0, 30.0):
            warnings.append(f"C{n}: FPS {info['fps']:.2f} la (thuong la 24 hoac 30) — ghi FPS thuc te vao manifest.")

    print(f"\n  Tong thoi luong: {total:.2f}s (mong doi {args.min_duration}-{args.max_duration}s)")
    if total < args.min_duration:
        warnings.append(f"Tong thoi luong {total:.2f}s NGAN hon {args.min_duration}s.")
    elif total > args.max_duration:
        warnings.append(f"Tong thoi luong {total:.2f}s DAI hon {args.max_duration}s.")
    for w in warnings:
        print(f"  [!] {w}")
    if issues:
        for msg in issues:
            print(f"  [X] {msg}")
        print(f"=> KET LUAN: FAIL ({len(issues)} loi) — tao lai clip loi (SKILL.md muc 9.2/14), khong upload clip loi len Drive.")
        return 1
    print("=> KET LUAN: PASS — clip dat chuan ky thuat (van can kiem tra bang mat: dung hero, dung mat, chuyen dong, khong chu).")
    return 0


if __name__ == "__main__":
    sys.exit(main())

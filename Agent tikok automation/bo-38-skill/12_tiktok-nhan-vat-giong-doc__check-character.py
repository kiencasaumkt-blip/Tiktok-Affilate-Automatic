#!/usr/bin/env python3
"""Check a 10-photo character set — TikTok Shop Affiliate.

Validates a local character folder before it enters production:
  - Exactly 10 photos: [code]-01 ... [code]-10 (code = character code
    chosen at setup, e.g. NV). Both filename forms are accepted:
    [code]-01.png (with hyphen) and [code]01.jpg (without hyphen).
  - Minimum mode (--min): only the 4 minimum photos are required
    (01 + 02 anchors, 01 looking-down 03, 01 close-up 07, SKILL.md 2.2).
    Without --min, all 10 photos are required.
  - Each file is a valid image (JPG/PNG, opens, size > 0).
  - Short side >= 1080px (enough for 1080x1920 video) — needs Pillow;
    without Pillow the pixel check is skipped (warned).
  - No duplicate photos (same SHA256 = same photo sent twice).
  - Correct naming (numbers 01-10, none missing, none duplicated).
  - No junk files (non-images, temp files).

Usage:
  python3 check-character.py /path/to/character-folder/
  python3 check-character.py /path/to/character-folder/ --code NV --min-side 1080
  python3 check-character.py /path/to/character-folder/ --min   (minimum 4 photos only)

Exit code: 0 = PASS, 1 = FAIL, 2 = input error.
"""

import argparse
import hashlib
import re
import sys
from pathlib import Path

IMG_EXTS = {".jpg", ".jpeg", ".png", ".webp"}
# Ca 2 dang ten file deu chap nhan: [ma]-NN.png (co gach noi) va [ma]NN.jpg (khong gach noi).
NAME_RE = re.compile(r"^(.+?)-?(\d{2})\.(jpg|jpeg|png|webp)$", re.I)
JUNK_NAMES = {".ds_store", "thumbs.db", "desktop.ini"}
JUNK_SUFFIXES = (".tmp", ".part", ".crdownload", "~", ".bak", ".swp")


def sha256_of(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def image_size(path):
    """Return (width, height) or None if Pillow is missing / file is not an image."""
    try:
        from PIL import Image
    except ImportError:
        return None
    try:
        with Image.open(path) as im:
            return im.size
    except Exception:
        return None


def main():
    ap = argparse.ArgumentParser(description="Kiem tra bo 10 anh nhan vat truoc khi dua vao san xuat.")
    ap.add_argument("folder", help="Duong dan folder nhan vat (ban local)")
    ap.add_argument("--code", default="NV", help="Ma nhan vat trong ten file (mac dinh NV)")
    ap.add_argument("--min-side", type=int, default=1080, help="Canh ngan toi thieu (pixel, mac dinh 1080)")
    ap.add_argument("--min", action="store_true",
                    help="Chi kiem tra bo TOI THIEU 4 anh (01, 02, 03, 07 — SKILL.md muc 2.2) thay vi du 10 anh")
    args = ap.parse_args()

    # So anh bat buoc: du 10 neu khong co --min, chi 4 anh toi thieu neu co --min.
    required_nums = {1, 2, 3, 7} if args.min else set(range(1, 11))

    folder = Path(args.folder)
    issues = []
    warnings = []

    if not folder.is_dir():
        print(f"Loi: khong tim thay folder {folder}", file=sys.stderr)
        return 2

    print(f"===== KET QUA KIEM TRA NHAN VAT: {folder} (ma {args.code}) =====")

    files = [f for f in sorted(folder.iterdir()) if f.is_file()]

    # 1. Junk files.
    for f in files:
        low = f.name.lower()
        if low in JUNK_NAMES or low.endswith(JUNK_SUFFIXES):
            warnings.append(f"File rac/tam: {f.name} — xoa truoc khi dua vao san xuat.")

    # 2. Naming + numbers (01-10, or 01/02/03/07 with --min).
    numbered = {}
    for f in files:
        m = NAME_RE.match(f.name)
        if not m:
            if f.suffix.lower() in IMG_EXTS:
                issues.append(f"Ten file sai quy uoc: '{f.name}' — phai la [{args.code}]-NN.jpg/png hoac [{args.code}]NN.jpg/png (NN = 01-10).")
            continue
        code, num, _ext = m.group(1), int(m.group(2)), m.group(3)
        if code.upper() != args.code.upper():
            warnings.append(f"Ma nhan vat trong '{f.name}' la '{code}', khac ma mong doi '{args.code}' — kiem tra co nham folder khach khac khong.")
        if num in numbered:
            issues.append(f"So {num:02d} bi trung: '{numbered[num]}' va '{f.name}'.")
        numbered[num] = f.name
    for n in sorted(required_nums):
        if n not in numbered:
            if args.min:
                issues.append(f"THIEU anh TOI THIEU goc {n:02d} ([{args.code}]-{n:02d}.jpg/png) — che do --min can du 4 anh 01, 02, 03, 07 (SKILL.md muc 2.2).")
            else:
                issues.append(f"THIEU anh goc {n:02d} ([{args.code}]-{n:02d}.jpg/png) — xem bang goc o SKILL.md muc 2.2.")

    # 3. Each photo: valid image, size, short side, duplicates.
    seen_hash = {}
    pil_ok = True
    try:
        import PIL  # noqa: F401
    except ImportError:
        pil_ok = False
        warnings.append("Khong co thu vien Pillow (pip install Pillow) — bo qua kiem tra kich thuoc anh (pixel); chi kiem tra ten file + SHA256 + kich thuoc file.")
    for n in sorted(numbered):
        name = numbered[n]
        path = folder / name
        size = path.stat().st_size
        if size == 0:
            issues.append(f"Anh {name} rong (0 byte).")
            continue
        sha = sha256_of(path)
        if sha in seen_hash:
            issues.append(f"Anh {name} TRUNG voi {seen_hash[sha]} (cung SHA256 — cung 1 anh gui 2 lan).")
        else:
            seen_hash[sha] = name
        if pil_ok:
            dims = image_size(path)
            if dims is None:
                issues.append(f"Anh {name} khong mo duoc (file loi hoac khong phai anh).")
            else:
                w, h = dims
                short = min(w, h)
                if short < args.min_side:
                    issues.append(f"Anh {name} canh ngan {short}px < {args.min_side}px — anh nho, clip se mo.")
                else:
                    print(f"  [✓] {name}: {w}x{h}, {size:,} byte")
        else:
            print(f"  [✓] {name}: {size:,} byte (chua kiem tra pixel — thieu Pillow)")

    # 4. Minimum viable set (2 anchors + 1 looking down + 1 close-up).
    # (Chi canh bao khi KHONG dung --min — voi --min, 4 anh nay da la bat buoc o muc 2.)
    have = set(numbered)
    minimum = {1, 2, 3, 7}
    if not args.min and not minimum.issubset(have) and have:
        missing_min = sorted(minimum - have)
        warnings.append(f"Thieu anh TOI THIEU de san xuat (2 anh neo 01+02, 1 nhin xuong 03, 1 can mat 07) — thieu: {', '.join(f'{n:02d}' for n in missing_min)}. Co du 4 anh nay thi san xuat duoc (han che goc); van yeu cau khach gui du 10.")

    for w in warnings:
        print(f"  [!] {w}")
    if issues:
        for msg in issues:
            print(f"  [X] {msg}")
        print(f"=> KET LUAN: FAIL ({len(issues)} loi) — yeu cau khach gui lai / bo sung anh truoc khi dua vao san xuat.")
        return 1
    if args.min:
        print("=> KET LUAN: PASS — bo 4 anh TOI THIEU du, dung chuan (01, 02, 03, 07); van yeu cau khach gui du 10 anh.")
    else:
        print("=> KET LUAN: PASS — bo 10 anh du, dung chuan, san sang dua vao san xuat.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

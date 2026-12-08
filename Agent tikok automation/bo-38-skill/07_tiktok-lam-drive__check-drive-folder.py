#!/usr/bin/env python3
"""Check a local slot folder before upload to Drive — TikTok Shop Affiliate.

Validates a staging slot folder against the Drive skill (SKILL.md):
  - Folder name matches `video [gio]` (e.g. video 0h30, video 13h) — strict:
    hour has no leading zero, minutes (if any) must be 30, hour 0 without
    minutes is invalid (there is no 0h slot). PASS: video 0h30, video 13h.
    FAIL: video 13h00 (write 13h), video 00h30 (leading zero), video 0h.
  - Required files present: script.md, script-tagged.md, product.md,
    hero image, storyboard, Flow clips, manifest-flow.md,
    canh-tram/ + manifest-tram.md.
  - File names follow the convention (flow-canh-C[N]-v[NN].mp4, tram-[NN].mp4).
  - No stale files: an old clip version (v01) left beside a newer one (v02)
    is a FAIL (SKILL.md 3.2 — only keep the approved version, delete the old one).
  - No temp/junk files (.tmp, ~, .DS_Store, Thumbs.db).
  - Clip count matches the expected scene count (default 8).

Usage:
  python3 check-drive-folder.py /path/to/folder-slot/
  python3 check-drive-folder.py /path/to/folder-slot/ --slot 0h30 --scenes 8

Exit code: 0 = PASS, 1 = FAIL, 2 = input error.
"""

import argparse
import os
import re
import sys
from pathlib import Path

# Ten folder slot hop le: `video [gio]` — gio khong co so 0 o dau, phut
# (neu co) chi duoc la 30, gio 0 khong co phut khong hop le (khong co slot 0h):
#   PASS: video 0h30, video 2h30, video 13h, video 22h30
#   FAIL: video 13h00 (phut 00 — viet 13h), video 00h30 (so 0 o dau),
#         video 0h (khong co slot 0h), video 0:30, video 8h00
SLOT_NAME_RE = re.compile(r"^video\s+(?:([1-9]|1\d|2[0-2])h|([0-9]|1\d|2[0-2])h30)$", re.I)
FLOW_CLIP_RE = re.compile(r"^flow-canh-C(\d+)-v(\d+)\.mp4$", re.I)
TRAM_RE = re.compile(r"^tram-(\d+)\.mp4$", re.I)
HERO_RE = re.compile(r"^hero-.+\.(png|jpg|jpeg|webp)$", re.I)
STORYBOARD_RE = re.compile(r"^storyboard-.+\.md$", re.I)
JUNK_NAMES = {".ds_store", "thumbs.db", "desktop.ini"}
JUNK_SUFFIXES = (".tmp", ".part", ".crdownload", "~", ".bak", ".swp")


def main():
    ap = argparse.ArgumentParser(description="Kiem tra folder slot local truoc khi upload len Drive.")
    ap.add_argument("folder", help="Duong dan folder slot (vi du: staging/0h30/)")
    ap.add_argument("--slot", default=None, help="Gio slot mong doi, vi du: 0h30 (de kiem tra ten folder)")
    ap.add_argument("--scenes", type=int, default=8, help="So canh mong doi (mac dinh 8)")
    args = ap.parse_args()

    folder = Path(args.folder)
    issues = []
    warnings = []

    if not folder.is_dir():
        print(f"Loi: khong tim thay folder {folder}", file=sys.stderr)
        return 2

    print(f"===== KET QUA KIEM TRA: {folder} =====")

    # 1. Folder name.
    name = folder.name
    m = SLOT_NAME_RE.match(name)
    if not m:
        issues.append(f"Ten folder '{name}' khong dung dinh dang 'video [gio]' (vi du: video 0h30, video 13h).")
    elif args.slot:
        expected = f"video {args.slot}"
        if name.lower() != expected.lower():
            issues.append(f"Ten folder '{name}' khong khop slot mong doi '{expected}'.")

    def check_file(label, path, required=True):
        ok = path.is_file()
        mark = "✓" if ok else ("X" if required else "!")
        print(f"  [{mark}] {label}: {path.name}")
        if not ok and required:
            issues.append(f"THIEU file bat buoc: {label} ({path.name})")
        elif not ok:
            warnings.append(f"Thieu file (khong bat buoc): {label} ({path.name})")
        return ok

    # 2. Required files at slot root.
    check_file("Kich ban thuong (cho Flow)", folder / "script.md")
    check_file("Kich ban tagged (cho Antigravity)", folder / "script-tagged.md")
    check_file("Thong tin san pham", folder / "product.md")
    check_file("Manifest Flow", folder / "manifest-flow.md")

    # 3. Hero image + storyboard (pattern match).
    heroes = [f for f in folder.iterdir() if f.is_file() and HERO_RE.match(f.name)]
    if heroes:
        print(f"  [✓] Anh hero: {', '.join(f.name for f in heroes)}")
    else:
        issues.append("THIEU anh hero (hero-[sku].png/.jpg/.webp).")
    boards = [f for f in folder.iterdir() if f.is_file() and STORYBOARD_RE.match(f.name)]
    if boards:
        print(f"  [✓] Storyboard: {', '.join(f.name for f in boards)}")
    else:
        issues.append("THIEU storyboard (storyboard-[sku].md).")

    # 4. Flow clips.
    clips = {}
    for f in sorted(folder.iterdir()):
        if not f.is_file():
            continue
        cm = FLOW_CLIP_RE.match(f.name)
        if cm:
            scene, ver = int(cm.group(1)), int(cm.group(2))
            clips.setdefault(scene, []).append((ver, f.name))
    if not clips:
        issues.append("THIEU clip Flow (flow-canh-C[N]-v[NN].mp4).")
    else:
        for scene in sorted(clips):
            versions = sorted(clips[scene])
            latest = versions[-1]
            if len(versions) > 1:
                stale = ", ".join(v[1] for v in versions[:-1])
                issues.append(f"Canh C{scene} co ban clip CU ({stale}) ben canh ban moi nhat {latest[1]} — chi giu ban da duyet, XOA ban cu (SKILL.md muc 3.2).")
            print(f"  [✓] Clip C{scene}: {latest[1]}")
        for n in range(1, args.scenes + 1):
            if n not in clips:
                issues.append(f"THIEU clip canh C{n} (flow-canh-C{n}-v*.mp4).")

    # 5. canh-tram subfolder.
    tram_dir = folder / "canh-tram"
    if not tram_dir.is_dir():
        issues.append("THIEU subfolder canh-tram/ (phai co, ke ca khi khong co clip tram).")
    else:
        check_file("Manifest tram", tram_dir / "manifest-tram.md")
        trams = [f for f in sorted(tram_dir.iterdir()) if f.is_file() and TRAM_RE.match(f.name)]
        if trams:
            print(f"  [✓] Clip tram: {len(trams)} file ({trams[0].name} ... {trams[-1].name})")
        else:
            warnings.append("Khong co clip tram nao trong canh-tram/ — ghi ro '0 clip tram dung duoc' trong manifest-tram.md.")

    # 6. Junk / temp files.
    for f in folder.rglob("*"):
        if not f.is_file():
            continue
        low = f.name.lower()
        if low in JUNK_NAMES or low.endswith(JUNK_SUFFIXES):
            warnings.append(f"File rac/tam: {f.relative_to(folder)} — xoa truoc khi upload.")

    # 7. Final + QC (expected only AFTER Antigravity — warn, don't fail).
    if not (folder / "final.mp4").is_file():
        warnings.append("Chua co final.mp4 (binh thuong neu Antigravity chua dung xong).")
    if not (folder / "phieu-qc.md").is_file():
        warnings.append("Chua co phieu-qc.md (binh thuong neu Final-QC chua xong).")
    if not (folder / "final.srt").is_file():
        warnings.append("Chua co final.srt (SRT tu ASR — binh thuong neu Final-QC chua xong).")
    if not (folder / "bang-dong-bo.md").is_file():
        warnings.append("Chua co bang-dong-bo.md (bang dong bo giong-hinh — binh thuong neu Final-QC chua xong).")

    for w in warnings:
        print(f"  [!] {w}")
    if issues:
        for msg in issues:
            print(f"  [X] {msg}")
        print(f"=> KET LUAN: FAIL ({len(issues)} loi) — sua tren may local truoc khi upload len Drive.")
        return 1
    print("=> KET LUAN: PASS — folder slot du file, dung quy uoc ten, san sang upload len Drive.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

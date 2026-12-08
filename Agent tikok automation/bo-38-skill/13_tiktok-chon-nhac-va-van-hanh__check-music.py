#!/usr/bin/env python3
"""Check a music choice before locking it — TikTok Shop Affiliate.

Validates a chosen track against music rule v5 (SKILL.md section 1):
  - Banned words/genres: phonk, chill, "Montagem da Chupeta", "Lthiago",
    and the known banned phonk tracks (matched as whole-word phrases,
    so variants like "AURA — Ogryzek" or "QUANTUM 2.0 (Sped Up)" are
    caught, while "Aurora" is not).
  - Volume in the RECOMMENDED range: -15dB to -5dB (or 15-40% when given
    as a percentage). Outside the range is a WARNING, not FAIL (D6).
    Start point is -10dB (~25-30%).
  - Not reused the same day (reads the music log, see log-music.py) -> FAIL.
  - Reused 1-7 days ago -> NOTE (warning, not FAIL, D5).
  - Has lyrics but no no-lyrics segment / instrumental version -> warning.

Usage:
  python3 check-music.py --track "Thành Đô" --artist "remix" --volume-db -10 \
      --log nhac-log.jsonl --date 2026-12-08
  python3 check-music.py --track "Sóng Gió" --volume-pct 25 --log nhac-log.jsonl \
      --lyrics --no-lyrics-segment

Exit code: 0 = PASS (warnings allowed), 1 = FAIL, 2 = input error.
"""

import argparse
import datetime
import json
import re
import sys
from pathlib import Path

BANNED_SUBSTRINGS = [
    "phonk", "chill", "montagem da chupeta", "lthiago",
]
# Ten bai cam (so khop theo cum tu nguyen cum — ke ca bien the ten bai).
BANNED_TRACKS = {
    "quantum 2.0", "aura", "no fear", "trollge phonk sped up",
    "dixie", "gta - phonka truck",
}


def norm(s):
    s = (s or "").lower().strip()
    s = re.sub(r"[^\w\s]", " ", s, flags=re.UNICODE)
    return re.sub(r"\s+", " ", s).strip()


def contains_phrase(haystack_norm, phrase_norm):
    """True neu cum tu xuat hien nguyen cum tu trong haystack (da chuan hoa).

    So khop theo ranh gioi tu (them khoang trang 2 dau) de "aura" bat
    "AURA — Ogryzek" nhung khong bat nham "Aurora".
    """
    return f" {phrase_norm} " in f" {haystack_norm} "


def read_log(path):
    records = []
    if not path or not Path(path).is_file():
        return records
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                records.append(json.loads(line))
            except ValueError:
                continue
    return records


def main():
    ap = argparse.ArgumentParser(description="Kiem tra bai nhac da chon truoc khi chot (quy tac nhac v5).")
    ap.add_argument("--track", required=True, help="Ten bai nhac")
    ap.add_argument("--artist", default="", help="Nghe si / ban remix (tuy chon)")
    ap.add_argument("--volume-db", type=float, default=-10, help="Am luong theo dB (mac dinh -10)")
    ap.add_argument("--volume-pct", type=float, default=None, help="Am luong theo %% (dung thay cho --volume-db)")
    ap.add_argument("--log", default=None, help="Duong dan file log nhac (JSONL)")
    ap.add_argument("--date", default=None, help="Ngay dang YYYY-MM-DD (mac dinh hom nay)")
    ap.add_argument("--lyrics", action="store_true", help="Bai co loi")
    ap.add_argument("--no-lyrics-segment", action="store_true", help="Dung doan khong loi cua bai co loi")
    args = ap.parse_args()

    issues = []
    warnings = []

    today = args.date or datetime.date.today().isoformat()
    try:
        day = datetime.date.fromisoformat(today)
    except ValueError:
        print(f"Loi: --date '{today}' khong dung dinh dang YYYY-MM-DD.", file=sys.stderr)
        return 2

    print(f"===== KET QUA KIEM TRA NHAC: {args.track} ({args.artist or 'khong ro nghe si'}) =====")

    # 1. Banned words / tracks.
    haystack = f"{args.track} {args.artist}".lower()
    for bad in BANNED_SUBSTRINGS:
        if bad in haystack:
            issues.append(f"Tu cam '{bad}' trong ten bai/nghe si — nhac phonk/chill/bai Rubik CAM (SKILL.md muc 1.2). Doi bai ngay.")
    haystack_n = norm(f"{args.track} {args.artist}")
    for bad in sorted(BANNED_TRACKS):
        if contains_phrase(haystack_n, norm(bad)):
            issues.append(f"Bai '{args.track}' chua bai CAM '{bad}' (phonk/Rubik) — doi bai ngay.")

    # 2. Volume — dai KHUYEN NGHI (D6): ngoai dai thi WARNING, khong FAIL.
    if args.volume_pct is not None:
        if not (15 <= args.volume_pct <= 40):
            warnings.append(f"Am luong {args.volume_pct}% ngoai DAI KHUYEN NGHI 15–40% (diem bat dau ~25–30%) — WARNING, khong FAIL (D6): nghe thu lai, nhac qua nho thi tang, at giong thi giam; van dung duoc neu nghe thu thay nhac ro + giong noi.")
        else:
            print(f"  [✓] Am luong {args.volume_pct}% (trong dai khuyen nghi 15–40%).")
    else:
        if not (-15 <= args.volume_db <= -5):
            warnings.append(f"Am luong {args.volume_db}dB ngoai DAI KHUYEN NGHI -15dB den -5dB (diem bat dau -10dB) — WARNING, khong FAIL (D6): nghe thu lai, nhac qua nho thi tang, at giong thi giam; van dung duoc neu nghe thu thay nhac ro + giong noi.")
        else:
            print(f"  [✓] Am luong {args.volume_db}dB (trong dai khuyen nghi -15dB den -5dB).")

    # 3. Reuse (needs the log).
    records = read_log(args.log)
    if args.log and not records and not Path(args.log).is_file():
        warnings.append(f"Khong co file log nhac ({args.log}) — khong kiem tra duoc trung bai. Ghi log bang log-music.py sau khi dang (SKILL.md muc 1.9).")
    track_n = norm(args.track)
    for r in records:
        if norm(r.get("track", "")) != track_n:
            continue
        r_date = r.get("date", "")
        try:
            d = datetime.date.fromisoformat(r_date)
        except ValueError:
            continue
        if r_date == today:
            issues.append(f"TRUNG BAI trong ngay {today}: bai '{args.track}' da dung cho slot {r.get('slot', '?')} — khong dung lai cung 1 bai trong cung ngay. Doi bai khac.")
        elif 0 < (day - d).days <= 7:
            warnings.append(f"NOTE (D5): bai '{args.track}' da dung ngay {r_date} (slot {r.get('slot', '?')}, {(day - d).days} ngay truoc) — trung bai 1–7 ngay truoc, KHONG CHAN; uu tien bai moi, dung lai duoc neu khong co bai khac hop mood.")
    if records:
        print(f"  [✓] Da doi chieu log nhac ({len(records)} dong).")

    # 4. Lyrics.
    if args.lyrics and not args.no_lyrics_segment:
        warnings.append("Bai CO LOI ma khong dung doan khong loi — loi bai hat de lan vao giong doc, nghe bi roi. Dung ban khong loi / KO VOCAL, hoac chon doan khong loi cua bai do (--no-lyrics-segment).")
    elif args.lyrics:
        print("  [✓] Bai co loi — dung doan khong loi.")
    else:
        print("  [✓] Bai khong loi (hoac ban khong loi / KO VOCAL).")

    for w in warnings:
        print(f"  [!] {w}")
    if issues:
        for msg in issues:
            print(f"  [X] {msg}")
        print(f"=> KET LUAN: FAIL ({len(issues)} loi) — doi bai / chinh am luong truoc khi chot.")
        return 1
    print("=> KET LUAN: PASS — bai nhac dung quy tac v5, san sang chot.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Log used music + list the log — TikTok Shop Affiliate.

Writes one JSON record per posted video so the same track is never
reused the same day (and preferably not within 7 days), and lists what
was already used before picking music for a new video.

Record fields: date, slot, track, artist, volume_db, lyrics
("no-lyrics" / "lyrics-segment" / "lyrics"), mood.

Usage — write a record (after posting):
  python3 log-music.py --log nhac-log.jsonl --date 2026-12-08 --slot 20h30 \
      --track "Thành Đô" --artist "remix" --volume-db -10 --mood "nhà cửa ấm cúng"
  python3 log-music.py --log nhac-log.jsonl --date 2026-12-08 --slot 0h30 \
      --track "Sóng Gió" --volume-db -10 --lyrics --no-lyrics-segment --mood "Gen Z vui"

Usage — list:
  python3 log-music.py --log nhac-log.jsonl --list --date 2026-12-08
  python3 log-music.py --log nhac-log.jsonl --list --days 7
    (--days N liet ke dung N ngay TRUOC hom nay — khong tinh hom nay;
     log hom nay xem bang --list --date <ngay>. Dong log co ngay sai
     dinh dang thi bo qua, khong crash.)

Exit code: 0 = OK, 1 = nothing found / bad input, 2 = usage error.
"""

import argparse
import datetime
import json
import sys
from pathlib import Path


def parse_date(s):
    """Parse YYYY-MM-DD, tra ve None neu sai dinh dang (khong raise)."""
    try:
        return datetime.date.fromisoformat(s)
    except (ValueError, TypeError):
        return None


def read_log(path):
    records = []
    p = Path(path)
    if not p.is_file():
        return records
    with open(p, encoding="utf-8") as f:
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
    ap = argparse.ArgumentParser(description="Ghi log nhac da dung + xem log nhac.")
    ap.add_argument("--log", required=True, help="Duong dan file log nhac (JSONL)")
    ap.add_argument("--date", default=None, help="Ngay YYYY-MM-DD (mac dinh hom nay)")
    ap.add_argument("--slot", default=None, help="Khung gio (vi du 20h30)")
    ap.add_argument("--track", default=None, help="Ten bai nhac (ghi log)")
    ap.add_argument("--artist", default="", help="Nghe si / ban remix")
    ap.add_argument("--volume-db", type=float, default=-10, help="Am luong theo dB (mac dinh -10)")
    ap.add_argument("--mood", default="", help="Mood video (vi du 'nha cua am cung')")
    ap.add_argument("--lyrics", action="store_true", help="Bai co loi")
    ap.add_argument("--no-lyrics-segment", action="store_true", help="Dung doan khong loi cua bai co loi")
    ap.add_argument("--list", action="store_true", help="Liet ke log thay vi ghi log")
    ap.add_argument("--days", type=int, default=None, help="Liet ke log trong N ngay gan nhat (dung voi --list)")
    args = ap.parse_args()

    today = args.date or datetime.date.today().isoformat()
    try:
        day = datetime.date.fromisoformat(today)
    except ValueError:
        print(f"Loi: --date '{today}' khong dung dinh dang YYYY-MM-DD.", file=sys.stderr)
        return 2

    if args.list:
        records = read_log(args.log)
        if args.days is not None:
            # Dung N ngay truoc hom nay: [hom nay - N, hom nay) — vi du
            # --days 7 tu 2026-12-08 liet ke 2026-12-01..2026-12-07 (7 ngay),
            # co bai ngay D-7, khong co bai ngay D-8, khong tinh hom nay.
            cutoff = day - datetime.timedelta(days=args.days)
            kept = []
            for r in records:
                d = parse_date(r.get("date"))
                if d is None:
                    print(f"  [!] Bo qua dong log ngay sai dinh dang: {r.get('date')!r} (bai '{r.get('track', '?')}')", file=sys.stderr)
                    continue
                if cutoff <= d < day:
                    kept.append(r)
            records = kept
            print(f"===== LOG NHAC {args.days} NGAY GAN NHAT ({cutoff} den {day - datetime.timedelta(days=1)}) =====")
        else:
            records = [r for r in records if r.get("date") == today]
            print(f"===== LOG NHAC NGAY {today} =====")
        if not records:
            print("  (chua co bai nao trong log)")
            return 1
        for r in records:
            print(f"  {r.get('date')} {r.get('slot', '?'):>6} | {r.get('track')} "
                  f"({r.get('artist', '')}) | {r.get('volume_db')}dB | "
                  f"{r.get('lyrics')} | {r.get('mood', '')}")
        print(f"  Tong: {len(records)} bai.")
        return 0

    # Write a record.
    if not args.track or not args.slot:
        print("Loi: ghi log can --track va --slot.", file=sys.stderr)
        return 2
    lyrics = "lyrics-segment" if (args.lyrics and args.no_lyrics_segment) else ("lyrics" if args.lyrics else "no-lyrics")
    record = {
        "date": today,
        "slot": args.slot,
        "track": args.track,
        "artist": args.artist,
        "volume_db": args.volume_db,
        "lyrics": lyrics,
        "mood": args.mood,
    }
    with open(args.log, "a", encoding="utf-8") as f:
        f.write(json.dumps(record, ensure_ascii=False) + "\n")
    print(f"Da ghi log: {today} {args.slot} | {args.track} ({args.artist}) | {args.volume_db}dB | {lyrics} | {args.mood}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

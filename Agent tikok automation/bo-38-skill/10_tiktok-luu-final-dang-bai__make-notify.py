#!/usr/bin/env python3
"""Make the one-line notification — TikTok Shop Affiliate.

Builds the exact notification line after a verified post (SKILL.md 13.1)
and applies the night rule (00:00-05:00: stay silent unless there is an
error).

Success notification (exact format):
  Mình đã đăng video khung giờ [X], sản phẩm là [Y] — [Link video].

[X] = planned slot (e.g. 20h30) even if posted late.
[Y] = short product name.
[Link] = full video URL: https://www.tiktok.com/@[kenh]/video/[video_id]

Error notification (short, with the facts):
  [Slot] [Sản phẩm]: lỗi — [lỗi gì]. [Cần làm gì.]

Usage:
  python3 make-notify.py --slot 20h30 --product "Cốc sứ Noel" \
      --link "https://www.tiktok.com/@kenh/video/7716557172892552456" [--time 20:45]
  python3 make-notify.py --slot 0h30 --product "Son tint" \
      --error "sản phẩm chưa có trong Showcase, cần khách thêm bằng app" [--time 00:27]

--time defaults to now (local time). Format HH:MM (24h).

Exit code: 0 = OK (prints the line + SEND/HOLD decision),
           1 = invalid input, 2 = usage error.
"""

import argparse
import datetime
import re
import sys

SLOT_RE = re.compile(r"^([01]?\d|2[0-3])h(30)?$")
# Dinh dang slot dung: "13h" (khong phut) hoac "0h30"/"20h30" (30 phut).
# "13h00" BI TU CHOI — dinh dang dung la "13h". Cac phut khac 30
# (vd: 13h15) cung bi tu choi vi khong co slot nao nhu vay.
LINK_RE = re.compile(r"^https://www\.tiktok\.com/@[^/]+/video/\d+$")

NIGHT_START = 0   # 00:00
NIGHT_END = 5     # 05:00 (exclusive)


def parse_time(s):
    try:
        h, m = s.split(":")
        return datetime.time(int(h), int(m))
    except (ValueError, AttributeError):
        return None


def main():
    ap = argparse.ArgumentParser(description="Tao dong thong bao sau khi dang (dung mau + quy tac ban dem).")
    ap.add_argument("--slot", required=True, help="Khung gio KE HOACH, vi du: 20h30, 0h30, 13h")
    ap.add_argument("--product", required=True, help="Ten san pham (ngan gon)")
    ap.add_argument("--link", default=None, help="Link video day du (bat buoc neu dang thanh cong)")
    ap.add_argument("--error", default=None, help="Mo ta loi (neu video loi / khong dang duoc)")
    ap.add_argument("--time", default=None, help="Gio hien tai HH:MM (mac dinh: gio hien tai)")
    args = ap.parse_args()

    if not SLOT_RE.match(args.slot):
        print(f"Loi: slot '{args.slot}' khong dung dinh dang gio (vi du: 0h30, 20h30, 13h).", file=sys.stderr)
        return 1
    if args.error is None and not args.link:
        print("Loi: dang thanh cong thi phai co --link; neu loi thi dung --error.", file=sys.stderr)
        return 1
    if args.link and not LINK_RE.match(args.link):
        print(f"Loi: link '{args.link}' khong dung dinh dang https://www.tiktok.com/@[kenh]/video/[video_id].", file=sys.stderr)
        return 1

    now = parse_time(args.time) if args.time else datetime.datetime.now().time()
    if now is None:
        print(f"Loi: --time '{args.time}' khong dung dinh dang HH:MM.", file=sys.stderr)
        return 1
    is_night = NIGHT_START <= now.hour < NIGHT_END

    if args.error:
        line = f"[{args.slot}] {args.product}: lỗi — {args.error}."
        print(line)
        print("=> NHẮN LỖI NGAY (ke ca ban dem — quy tac ban dem chi im lang khi KHONG co loi).")
        return 0

    line = f"Mình đã đăng video khung giờ {args.slot}, sản phẩm là {args.product} — {args.link}."
    print(line)
    if is_night:
        print(f"=> IM LẶNG (hien tai {now.strftime('%H:%M')} — khung 0h–5h, khong loi thi khong nhan; tong hop bao cao vao buoi sang neu khach yeu cau).")
    else:
        print("=> NHẮN NGAY (1 dong nay cho khach).")
    return 0


if __name__ == "__main__":
    sys.exit(main())

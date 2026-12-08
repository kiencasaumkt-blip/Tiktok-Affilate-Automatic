#!/usr/bin/env python3
"""Product hard-filter validator — TikTok Shop Affiliate product selection.

Checks a candidate product against the hard filters (SKILL.md section 3)
and the banned list (SKILL.md section 15). Does NOT score Win Index
(use win-index.py for that) and does NOT verify GMV Max (app-only).

Usage:
  python3 check-product.py --id 1729649079007545884 --rating 4.7 --shop 4.7 \\
      --commission 12 --price 82000 --stock 115700 --name "Hop vai 66L"
  python3 check-product.py --json product.json
  python3 check-product.py --id 1731387361587463422 --rating 4.5 --shop 4.7 \\
      --commission 10 --price 100000

JSON format (product.json):
  {
    "id": "1729649079007545884",
    "name": "Hop vai 66L",
    "rating": 4.7,
    "shop_rating": 4.7,
    "commission_pct": 12,
    "commission_per_order": 9840,
    "price": 82000,
    "stock": 115700
  }

Rules:
  - Product rating (or score) >= 4.5
  - Shop rating >= 4.7
  - Real commission >= 5% (prefer >= 12% or >= 10,000 VND/order — warning only)
  - Price: preferred range 39,000-199,000 VND (esp. 49,000-129,000) — warning only
  - Stock: must be > 0 when known; UNKNOWN stock -> TEST NHO (not DAT)
  - Product ID must NOT be in the banned list
  - Product NAME must NOT match a banned group (SKILL.md section 15.3:
    iPhone/Apple/Labubu/Pop Mart, knife/sharp blade/weapon/fire) -> LOAI
  - Missing a REQUIRED field (rating, shop rating, commission) -> CHO XAC MINH
  - Non-numeric value in a numeric field (e.g. "rating": "N/A") -> CHO XAC MINH,
    never a crash

Result: DAT / TEST NHO / CHO XAC MINH / LOAI, with a reason for every check.
"""

import argparse
import json
import re
import sys

# --- Hard thresholds (SKILL.md section 3) ---
MIN_RATING = 4.5
MIN_SHOP_RATING = 4.7
MIN_COMMISSION_PCT = 5.0
PREF_COMMISSION_PCT = 12.0
PREF_COMMISSION_PER_ORDER = 10000
PRICE_PREF_MIN = 39000
PRICE_PREF_MAX = 199000
PRICE_BEST_MIN = 49000
PRICE_BEST_MAX = 129000

# --- Banned list (SKILL.md section 15). Update here when a new product is banned. ---
BANNED = {
    "1731387361587463422": "Tai nghe A10 PRO — bi phat hang gia (mat diem CHR, khang cao bi tu choi). TUYET DOI khong lam lai.",
    "1730016045114428341": "Hunonic SK01 — shop rating 4.0 < 4.7 + bi gan co cam.",
    "1729518864824764502": "Giay TOP GIA — dong giay bi cam (ca khan giay TOP GIA moi bien the).",
}
# Same product line as a banned ID (name match) — warn, do not auto-fail.
BANNED_NAME_HINTS = [
    ("giay top gia", "Cung dong voi Giay TOP GIA bi cam — kiem tra Product ID ky truoc khi chot."),
    ("khan giay top gia", "Cung dong voi Giay TOP GIA bi cam — kiem tra Product ID ky truoc khi chot."),
    ("a10 pro", "Ten trung voi Tai nghe A10 PRO bi cam — kiem tra Product ID ky truoc khi chot."),
    ("hunonic sk01", "Ten trung voi Hunonic SK01 bi cam — kiem tra Product ID ky truoc khi chot."),
]
OUT_OF_STOCK = {
    "1734075380452656281": "Bep hong ngoai Sunhouse SHD6011 — da het hang, khong dung lai.",
}

# --- Banned groups by NAME (SKILL.md section 15.3). Name match = LOAI, not a warning. ---
# Each entry: (regex pattern, reason). Matched case-insensitively against the
# lowercased product name. Word boundaries keep "dao" from matching inside
# unrelated words; "apple" only matches the standalone word (brand), not
# e.g. "pineapple" (kept out by the \b boundary as well).
BANNED_GROUPS = [
    (r"\biphone\b", "iPhone — nhom cam theo quy tac (muc 15.3)."),
    (r"\bapple\b", "Apple — nhom cam theo quy tac (muc 15.3)."),
    (r"\blabubu\b", "Labubu — nhom cam theo quy tac (muc 15.3)."),
    (r"pop\s*mart", "Pop Mart — nhom cam theo quy tac (muc 15.3)."),
    (r"blind\s*box", "Blind box — nhom cam theo quy tac (muc 15.3, Pop Mart blind box)."),
    (r"\bdao\b", "Dao — vat nguy hiem, LOAI tuyet doi (muc 14.5/15.3)."),
    (r"lưỡi", "Luoi sac — vat nguy hiem, LOAI tuyet doi (muc 14.5/15.3)."),
    (r"vũ khí", "Vu khi — vat nguy hiem, LOAI tuyet doi (muc 14.5/15.3)."),
    (r"\bsúng\b", "Sung — vat nguy hiem, LOAI tuyet doi (muc 14.5/15.3)."),
    (r"\blửa\b", "Lua — vat nguy hiem, LOAI tuyet doi (muc 14.5/15.3)."),
]


def to_float(value):
    """Parse a numeric field. Return None when missing or not a number
    (e.g. "N/A") — never raise ValueError on bad input data."""
    if value is None:
        return None
    if isinstance(value, bool):
        return None
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def check(product):
    """Return (verdict, checks) where checks is a list of (ok, label, detail)."""
    checks = []
    missing = []
    failed = []
    stock_unknown = False

    pid = str(product.get("id", "")).strip()
    name = str(product.get("name", "")).strip()

    # 1. Banned list (exact Product ID).
    if pid in BANNED:
        checks.append((False, "Danh sach cam", f"Product ID {pid} BI CAM: {BANNED[pid]}"))
        failed.append("trung danh sach cam")
    elif pid in OUT_OF_STOCK:
        checks.append((False, "Het hang", f"Product ID {pid}: {OUT_OF_STOCK[pid]}"))
        failed.append("het hang")
    else:
        checks.append((True, "Danh sach cam", f"Product ID {pid or '(chua nhap)'} khong trung danh sach cam."))
    # Name hint (warning only).
    lname = name.lower()
    for hint, msg in BANNED_NAME_HINTS:
        if hint in lname and pid not in BANNED:
            checks.append((None, "Canh bao ten", msg))

    # 1b. Banned groups by name (SKILL.md section 15.3) — hard FAIL, not a warning.
    for pattern, reason in BANNED_GROUPS:
        if re.search(pattern, lname):
            checks.append((False, "Nhom cam (muc 15.3)", f"Ten san pham trung nhom cam: {reason}"))
            failed.append(f"trung nhom cam (muc 15.3): {reason}")
            break

    # 2. Product rating.
    rating_raw = product.get("rating")
    rating = to_float(rating_raw)
    if rating is None:
        if rating_raw is None:
            checks.append((None, "Rating san pham", "THIEU — chua co du lieu (CHO XAC MINH)."))
        else:
            checks.append((None, "Rating san pham", f"GIA TRI KHONG PHAI SO ({rating_raw!r}) — khong xac minh duoc (CHO XAC MINH)."))
        missing.append("rating san pham")
    elif rating >= MIN_RATING:
        checks.append((True, "Rating san pham", f"{rating} >= {MIN_RATING} — DAT."))
    else:
        checks.append((False, "Rating san pham", f"{rating} < {MIN_RATING} — LOAI."))
        failed.append(f"rating san pham {rating} < {MIN_RATING}")

    # 3. Shop rating.
    shop_raw = product.get("shop_rating")
    shop = to_float(shop_raw)
    if shop is None:
        if shop_raw is None:
            checks.append((None, "Rating shop", "THIEU — chua co du lieu (CHO XAC MINH)."))
        else:
            checks.append((None, "Rating shop", f"GIA TRI KHONG PHAI SO ({shop_raw!r}) — khong xac minh duoc (CHO XAC MINH)."))
        missing.append("rating shop")
    elif shop >= MIN_SHOP_RATING:
        checks.append((True, "Rating shop", f"{shop} >= {MIN_SHOP_RATING} — DAT."))
    else:
        checks.append((False, "Rating shop", f"{shop} < {MIN_SHOP_RATING} — LOAI."))
        failed.append(f"rating shop {shop} < {MIN_SHOP_RATING}")

    # 4. Commission.
    comm_raw = product.get("commission_pct")
    comm = to_float(comm_raw)
    if comm is None:
        if comm_raw is None:
            checks.append((None, "Hoa hong", "THIEU — chua co du lieu (CHO XAC MINH)."))
        else:
            checks.append((None, "Hoa hong", f"GIA TRI KHONG PHAI SO ({comm_raw!r}) — khong xac minh duoc (CHO XAC MINH)."))
        missing.append("hoa hong")
    elif comm >= MIN_COMMISSION_PCT:
        detail = f"{comm}% >= {MIN_COMMISSION_PCT}% — DAT."
        if comm < PREF_COMMISSION_PCT:
            detail += f" (duoi muc uu tien {PREF_COMMISSION_PCT}%, khong loai)."
        checks.append((True, "Hoa hong", detail))
    else:
        checks.append((False, "Hoa hong", f"{comm}% < {MIN_COMMISSION_PCT}% — LOAI."))
        failed.append(f"hoa hong {comm}% < {MIN_COMMISSION_PCT}%")
    cpo = to_float(product.get("commission_per_order"))
    if cpo is not None and cpo >= PREF_COMMISSION_PER_ORDER:
        checks.append((True, "Hoa hong/don", f"{cpo:,.0f} VND/don >= {PREF_COMMISSION_PER_ORDER:,.0f} — muc uu tien."))

    # 5. Price (preferred range — warning only, never a fail by itself).
    price_raw = product.get("price")
    price = to_float(price_raw)
    if price is None:
        if price_raw is None:
            checks.append((None, "Gia", "THIEU — chua co gia SKU hero live (can kiem tra truoc khi chot)."))
        else:
            checks.append((None, "Gia", f"GIA TRI KHONG PHAI SO ({price_raw!r}) — can kiem tra lai gia SKU hero live truoc khi chot."))
    elif PRICE_BEST_MIN <= price <= PRICE_BEST_MAX:
        checks.append((True, "Gia", f"{price:,.0f} VND — trong vung uu tien nhat ({PRICE_BEST_MIN:,.0f}-{PRICE_BEST_MAX:,.0f})."))
    elif PRICE_PREF_MIN <= price <= PRICE_PREF_MAX:
        checks.append((True, "Gia", f"{price:,.0f} VND — trong vung uu tien ({PRICE_PREF_MIN:,.0f}-{PRICE_PREF_MAX:,.0f})."))
    else:
        checks.append((None, "Gia", f"{price:,.0f} VND — NGOAI vung uu tien ({PRICE_PREF_MIN:,.0f}-{PRICE_PREF_MAX:,.0f}). Van duoc chon neu EPM/bang chung chuyen doi tot — khong loai chi vi gia."))

    # 6. Stock. Unknown stock -> TEST NHO at best (SKILL.md section 3.5),
    # never DAT: stock was never verified.
    stock_raw = product.get("stock")
    stock = to_float(stock_raw)
    if stock is None:
        if stock_raw is None:
            checks.append((None, "Ton kho", "THIEU — chua thay so ton. Can xac minh kha nang dat SKU va giao hang; chi TEST NHO neu cac dieu kien cung khac dat."))
        else:
            checks.append((None, "Ton kho", f"GIA TRI KHONG PHAI SO ({stock_raw!r}) — chua xac minh duoc ton kho; chi TEST NHO neu cac dieu kien cung khac dat."))
        stock_unknown = True
    elif stock > 0:
        checks.append((True, "Ton kho", f"Con {stock:,.0f} — DAT."))
    else:
        checks.append((False, "Ton kho", "Het hang (0) — LOAI."))
        failed.append("het hang")

    if failed:
        verdict = "LOAI"
    elif missing:
        verdict = "CHO XAC MINH"
    elif stock_unknown:
        verdict = "TEST NHO"
    else:
        verdict = "DAT"
    return verdict, checks, missing, failed


def load_json(path):
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    if isinstance(data, list):
        return data
    return [data]


def main():
    ap = argparse.ArgumentParser(description="Kiem tra loc cung + danh sach cam cho san pham TikTok Shop Affiliate.")
    ap.add_argument("--json", help="File JSON chua 1 san pham hoac danh sach san pham")
    ap.add_argument("--id", dest="pid", help="Product ID")
    ap.add_argument("--name", help="Ten san pham")
    ap.add_argument("--rating", type=float, help="Rating san pham (sao)")
    ap.add_argument("--shop", type=float, dest="shop_rating", help="Rating shop (sao)")
    ap.add_argument("--commission", type=float, dest="commission_pct", help="Hoa hong thuc (%)")
    ap.add_argument("--commission-per-order", type=float, help="Hoa hong moi don (VND)")
    ap.add_argument("--price", type=float, help="Gia SKU hero (VND)")
    ap.add_argument("--stock", type=float, help="Ton kho")
    args = ap.parse_args()

    products = []
    if args.json:
        try:
            products = load_json(args.json)
        except (OSError, ValueError) as e:
            print(f"Loi doc file JSON: {e}", file=sys.stderr)
            return 2
    else:
        products = [{
            "id": args.pid or "",
            "name": args.name or "",
            "rating": args.rating,
            "shop_rating": args.shop_rating,
            "commission_pct": args.commission_pct,
            "commission_per_order": args.commission_per_order,
            "price": args.price,
            "stock": args.stock,
        }]

    overall_fail = False
    for p in products:
        verdict, checks, missing, failed = check(p)
        title = (p.get("name") or "(chua dat ten)").strip()
        pid = str(p.get("id", "")).strip()
        print(f"\n===== {title}  [ID: {pid or 'chua nhap'}] =====")
        for ok, label, detail in checks:
            mark = "✓" if ok is True else ("✗" if ok is False else "!")
            print(f"  [{mark}] {label}: {detail}")
        print(f"  => KET LUAN: {verdict}")
        if verdict == "LOAI":
            print(f"     Ly do loai: {'; '.join(failed)}")
            overall_fail = True
        elif verdict == "CHO XAC MINH":
            print(f"     Thieu du lieu: {'; '.join(missing)} — khong chot, kiem tra lai trong app.")
        elif verdict == "TEST NHO":
            print("     Qua loc cung nhung CHUA XAC MINH ton kho — chi chot lam 1 video test (muc 3.5), khong chot DAT.")
        else:
            print("     Qua loc cung — di tiep sang phuong phap WIN (GMV Max + don 7 ngay + creator) va cham Win Index.")
    return 1 if overall_fail else 0


if __name__ == "__main__":
    sys.exit(main())

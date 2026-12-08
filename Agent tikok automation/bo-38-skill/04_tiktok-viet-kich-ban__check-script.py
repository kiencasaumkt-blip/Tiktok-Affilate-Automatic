#!/usr/bin/env python3
"""Check a PLAIN script (script.md) — TikTok Shop Affiliate script writing.

Validates the plain script (voice only, no emotional commands) against the
rules in SKILL.md:
  - No exact prices (only the MASKED form is allowed, see --price check).
  - No banned price phrasing ("chi con hon / chi hon / con hon + so",
    "chua den XXX ca" with a specific number).
  - No absolute words ("cuc ky", "so 1", "100%", "tot nhat", "cam ket"...).
  - No bracket tags at all (the plain script has no emotional commands).
  - No SSML/XML tags.
  - Estimated duration 30-45s (words / 2.7 per second; reference only).
  - Ends with a CTA (mentions the cart / buying in the last lines).

Usage:
  python3 check-script.py script.md
  python3 check-script.py script.md --price 178000
  python3 check-script.py script.md --price 98010 --words-per-second 2.7

Exit code: 0 = PASS, 1 = FAIL.
"""

import argparse
import re
import sys

# --- Banned absolute words (SKILL.md 9.3) ---
ABSOLUTES = [
    "cực kỳ", "cực kì", "số 1", "số một", "100%", "tốt nhất", "cam kết",
    "duy nhất", "hoàn hảo", "rẻ nhất", "xịn nhất", "đỉnh nhất",
    "tuyệt đối", "không thể chê", "vô địch",
]

# --- Banned price phrasing ---
BANNED_PRICE_PHRASES = [
    (re.compile(r"chỉ\s+còn\s+hơn\s+\d", re.I), "'chỉ còn hơn + số'"),
    (re.compile(r"chỉ\s+hơn\s+\d", re.I), "'chỉ hơn + số'"),
    (re.compile(r"còn\s+hơn\s+\d", re.I), "'còn hơn + số'"),
    (re.compile(r"chưa\s+đến\s+\d", re.I), "'chưa đến XXX cá' với XXX cụ thể"),
]

# Exact price patterns. Masked forms ("1xx cá", "5x cá", "vài chục nghìn")
# and product specs ("450ml", "66L", "20m", "300 cái") must NOT match.
EXACT_PRICE_PATTERNS = [
    # Number with thousand separators: 178.000, 98.010, 199.949, 58,999
    (re.compile(r"\d{1,3}([.,]\d{3})+\s*(đ|₫|đồng|k|nghìn|ngàn|triệu)?", re.I), "số giá có dấu phân cách hàng nghìn"),
    # Number + price unit: 178 nghìn, 100 nghìn, 98000đ, 178k, 2 triệu
    (re.compile(r"\d[\d.,]*\s*(nghìn|ngàn|triệu)\s*(đồng|đ)?", re.I), "số + đơn vị giá (nghìn/triệu)"),
    (re.compile(r"\d[\d.,]*\s*(đ|₫)\b", re.I), "số + đ/₫"),
    (re.compile(r"\d[\d.,]*\s*k\b", re.I), "số + k (nghìn)"),
]

# Allowed masked price forms — these are NOT exact prices.
MASKED_RE = re.compile(r"\d\s*x{1,2}\s*cá", re.I)  # 1xx cá, 5x cá, 2xx cá
MASKED_WORDS_RE = re.compile(r"(vài|mấy)\s+chục\s+nghìn", re.I)  # vài/mấy chục nghìn

# Sales/view counts are NOT prices: "hơn 100 nghìn người đã mua",
# "đã bán 151,6K", "2 triệu lượt xem". A number+unit is a COUNT (not a
# price) when it is tied to a sales/view context — "đã bán" / "bán được"
# right before it, or "người" / "lượt" / "đơn" / "khách" right after it.
# "giá 178 nghìn" has neither, so it is still flagged as an exact price.
COUNT_BEFORE_RE = re.compile(
    r"(đã\s+bán|bán\s+được|bán\s+ra|lượt\s+(xem|mua|bán)|người\s+(xem|mua)|đánh\s+giá|khách\s+đã\s+mua)\s*$", re.I)
COUNT_AFTER_RE = re.compile(r"^\s*(người|lượt|đơn|khách|cái)\b", re.I)


def is_sales_count(line, match):
    """True if a number+unit match is a sales/view count, not a price."""
    before = line[max(0, match.start() - 25):match.start()]
    after = line[match.end():match.end() + 25]
    return bool(COUNT_BEFORE_RE.search(before) or COUNT_AFTER_RE.match(after))

# Any [...] tag is forbidden in the plain script.
BRACKET_TAG_RE = re.compile(r"\[[^\]]+\]")
# Any <...> tag (SSML) is forbidden.
XML_TAG_RE = re.compile(r"<[a-zA-Z/][^>]*>")

# CTA keywords expected near the end of the script.
CTA_WORDS = ["giỏ hàng", "giỏ", "bấm", "mua", "chọn", "đặt hàng", "tậu", "sắm", "chốt"]


def expected_masked(price):
    """Return the correct masked form for a live price (SKILL.md 6.2)."""
    if 70000 <= price <= 99000:
        return ("vài chục nghìn", "mấy chục nghìn")
    s = str(int(price))
    first = s[0]
    if price < 100000:
        return (f"{first}x cá",)
    return (f"{first}xx cá",)


def check_masked_against_price(text, price):
    """Check masked forms in the text match the live price. Return issues."""
    issues = []
    expected = expected_masked(price)
    found_digit = MASKED_RE.findall(text)
    found_words = MASKED_WORDS_RE.findall(text)
    if 70000 <= price <= 99000:
        if found_digit:
            issues.append(f"Gia {price:,.0f} nam trong 70.000-99.000 — phai noi 'vài chục nghìn'/'mấy chục nghìn' (KHONG con so), nhung script viet: {found_digit}")
        if not found_words and not found_digit:
            pass  # No price mentioned at all — fine.
    else:
        if found_words:
            issues.append(f"Gia {price:,.0f} ngoai 70.000-99.000 — phai dung dang '{expected[0]}', nhung script viet 'vài/mấy chục nghìn'.")
        for f in found_digit:
            norm = re.sub(r"\s+", " ", f).strip().lower()
            if norm not in [e.lower() for e in expected]:
                issues.append(f"Gia {price:,.0f} — dang CHE dung la '{expected[0]}', nhung script viet '{f}'.")
    return issues


def check(text, price=None, wps=2.7):
    issues = []   # (line_no, message) — FAIL
    warnings = []  # (line_no, message) — warning only
    lines = text.splitlines()

    for i, line in enumerate(lines, 1):
        # Exact prices (skip lines that only contain a masked form).
        for pat, label in EXACT_PRICE_PATTERNS:
            for m in pat.finditer(line):
                # Sales/view counts ("hơn 100 nghìn người đã mua",
                # "đã bán 151,6K") are not prices — skip them.
                if is_sales_count(line, m):
                    continue
                # Skip if the match is part of a masked form (e.g. "1xx" has no separator, so it won't match; this is a safety net).
                if MASKED_RE.search(line[max(0, m.start() - 2):m.end() + 4]):
                    continue
                issues.append((i, f"Gia chinh xac ({label}): '{m.group(0).strip()}'"))
        # Banned price phrasing.
        for pat, label in BANNED_PRICE_PHRASES:
            if pat.search(line):
                issues.append((i, f"Dang gia cam {label}: '{line.strip()}'"))
        # Absolute words.
        low = line.lower()
        for w in ABSOLUTES:
            if w.lower() in low:
                issues.append((i, f"Tu tuyet doi: '{w}'"))
        # Bracket tags (none allowed in the plain script).
        for m in BRACKET_TAG_RE.finditer(line):
            issues.append((i, f"Tag [...] trong kich ban thuong (khong duoc co lenh cam xuc): '{m.group(0)}'"))
        # SSML / XML tags.
        for m in XML_TAG_RE.finditer(line):
            issues.append((i, f"Tag SSML/XML: '{m.group(0)}'"))

    # Masked form vs live price.
    if price is not None:
        for msg in check_masked_against_price(text, price):
            issues.append((0, msg))

    # Duration estimate.
    words = [w for w in re.split(r"\s+", text) if w]
    n_words = len(words)
    est_seconds = n_words / wps if wps > 0 else 0
    duration_note = f"So tu: {n_words} — uoc luong {est_seconds:.0f}s (toc do {wps} tu/giay)."
    if est_seconds < 30:
        warnings.append((0, duration_note + " NGAN hon 30s — can bo sung (xem SKILL.md 7.2)."))
    elif est_seconds > 45:
        warnings.append((0, duration_note + " DAI hon 45s — can rut ngan (xem SKILL.md 7.2)."))
    else:
        warnings.append((0, duration_note + " Trong khoang 30-45s."))

    # CTA check (last 3 non-empty lines).
    tail = [l for l in lines if l.strip()][-3:]
    tail_text = " ".join(tail).lower()
    if not any(w in tail_text for w in CTA_WORDS):
        warnings.append((0, "Khong thay loi keu goi hanh dong (gio hang/mua/bam) o cuoi kich ban — kiem tra lai CTA (SKILL.md 5.5)."))

    return issues, warnings, n_words, est_seconds


def main():
    ap = argparse.ArgumentParser(description="Kiem tra kich ban thuong (script.md).")
    ap.add_argument("file", help="File kich ban thuong (script.md)")
    ap.add_argument("--price", type=float, default=None, help="Gia live (VND) de kiem tra dang CHE")
    ap.add_argument("--words-per-second", type=float, default=2.7,
                    help="Toc do doc uoc luong (tu/giay). Mac dinh 2.7.")
    args = ap.parse_args()

    try:
        with open(args.file, encoding="utf-8") as f:
            text = f.read()
    except OSError as e:
        print(f"Loi doc file: {e}", file=sys.stderr)
        return 2

    issues, warnings, n_words, est = check(text, args.price, args.words_per_second)
    print(f"===== KET QUA KIEM TRA: {args.file} =====")
    print(f"So tu: {n_words} | Uoc luong: {est:.0f}s")
    for line_no, msg in warnings:
        where = f"dong {line_no}" if line_no else "chung"
        print(f"  [!] ({where}) {msg}")
    if issues:
        for line_no, msg in issues:
            where = f"dong {line_no}" if line_no else "chung"
            print(f"  [X] ({where}) {msg}")
        print(f"=> KET LUAN: FAIL ({len(issues)} loi) — bat Gemini sua (toi da 2 lan, SKILL.md 11.3).")
        return 1
    print("=> KET LUAN: PASS — kich ban thuong dat (van can kiem tra bang mat: claim PDP, dung SKU, goc dung slot).")
    return 0


if __name__ == "__main__":
    sys.exit(main())

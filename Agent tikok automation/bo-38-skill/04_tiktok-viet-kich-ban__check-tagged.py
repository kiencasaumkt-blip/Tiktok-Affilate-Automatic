#!/usr/bin/env python3
"""Check a TAGGED script (script-tagged.md) — TikTok Shop Affiliate script writing.

Validates the tagged script against the rules in SKILL.md:
  - Only allowed Voice Studio commands (see ALLOWED below).
  - Balanced open/close tags: [emphasis]...[/emphasis], [slow]...[/slow],
    [fast]...[/fast] (no closing before opening, no unclosed tag).
  - No ElevenLabs-style tags ([excited], [whispers], [happy], ...).
  - No SSML/XML tags.
  - Voice content (all [...] commands stripped) is IDENTICAL to the plain
    script (script.md): same words, same order. Punctuation may differ
    slightly (Gemini may add "..." / "!" while tagging).
  - No exact prices added (same price rules as check-script.py).

Usage:
  python3 check-tagged.py script-tagged.md script.md

Exit code: 0 = PASS, 1 = FAIL.
"""

import argparse
import re
import sys

# Allowed Voice Studio commands (SKILL.md 3.3).
# [pause], [pause 500ms], [pause 1.5s], [emphasis], [/emphasis],
# [slow], [/slow], [fast], [/fast], [laughter], [sigh]
ALLOWED_TAG_RE = re.compile(
    r"\[(pause(\s+\d+(\.\d+)?\s*(ms|s))?|emphasis|/emphasis|slow|/slow|fast|/fast|laughter|sigh)\]",
    re.I,
)
ANY_TAG_RE = re.compile(r"\[[^\]]+\]")
XML_TAG_RE = re.compile(r"<[a-zA-Z/][^>]*>")

# Same price rules as check-script.py (import-free duplicate for standalone use).
BANNED_PRICE_PHRASES = [
    (re.compile(r"chỉ\s+còn\s+hơn\s+\d", re.I), "'chỉ còn hơn + số'"),
    (re.compile(r"chỉ\s+hơn\s+\d", re.I), "'chỉ hơn + số'"),
    (re.compile(r"còn\s+hơn\s+\d", re.I), "'còn hơn + số'"),
    (re.compile(r"chưa\s+đến\s+\d", re.I), "'chưa đến XXX cá' với XXX cụ thể"),
]
EXACT_PRICE_PATTERNS = [
    (re.compile(r"\d{1,3}([.,]\d{3})+\s*(đ|₫|đồng|k|nghìn|ngàn|triệu)?", re.I), "số giá có dấu phân cách hàng nghìn"),
    (re.compile(r"\d[\d.,]*\s*(nghìn|ngàn|triệu)\s*(đồng|đ)?", re.I), "số + đơn vị giá (nghìn/triệu)"),
    (re.compile(r"\d[\d.,]*\s*(đ|₫)\b", re.I), "số + đ/₫"),
    (re.compile(r"\d[\d.,]*\s*k\b", re.I), "số + k (nghìn)"),
]
ABSOLUTES = [
    "cực kỳ", "cực kì", "số 1", "số một", "100%", "tốt nhất", "cam kết",
    "duy nhất", "hoàn hảo", "rẻ nhất", "xịn nhất", "đỉnh nhất",
    "tuyệt đối", "không thể chê", "vô địch",
]
MASKED_RE = re.compile(r"\d\s*x{1,2}\s*cá", re.I)

# [pause] with a bare number and NO unit ([pause 5], [pause 500]) is NOT
# allowed — only [pause], [pause 500ms] and [pause 1.5s] (SKILL.md 3.3).
UNIT_LESS_PAUSE_RE = re.compile(r"\[pause\s+\d+(\.\d+)?\s*\]", re.I)

# Sales/view counts are NOT prices (same rule as check-script.py):
# "hơn 100 nghìn người đã mua", "đã bán 151,6K", "2 triệu lượt xem".
COUNT_BEFORE_RE = re.compile(
    r"(đã\s+bán|bán\s+được|bán\s+ra|lượt\s+(xem|mua|bán)|người\s+(xem|mua)|đánh\s+giá|khách\s+đã\s+mua)\s*$", re.I)
COUNT_AFTER_RE = re.compile(r"^\s*(người|lượt|đơn|khách|cái)\b", re.I)


def is_sales_count(line, match):
    """True if a number+unit match is a sales/view count, not a price."""
    before = line[max(0, match.start() - 25):match.start()]
    after = line[match.end():match.end() + 25]
    return bool(COUNT_BEFORE_RE.search(before) or COUNT_AFTER_RE.match(after))


def strip_tags(text):
    """Remove all [...] commands, return the bare voice text."""
    return ANY_TAG_RE.sub(" ", text)


def normalize_words(text):
    """Lowercase words, strip punctuation, drop empties — for content comparison."""
    text = text.lower()
    text = re.sub(r"[^\w\sÀ-ỹ]", " ", text, flags=re.UNICODE)
    return [w for w in text.split() if w]


def check_balance(text):
    """Check paired tags balance AND nesting order (stack-based).

    A close tag must match the most recently opened tag:
    [emphasis][slow]...[/slow][/emphasis] is OK, but
    [emphasis][slow]...[/emphasis][/slow] is a cross-nesting error.
    Checking each tag type separately cannot catch this, so one shared
    stack tracks all three paired tags. Return list of issue strings.
    """
    issues = []
    stack = []  # [(name, position)]
    for m in re.finditer(r"\[(/?)(emphasis|slow|fast)\]", text, re.I):
        closing, name = m.group(1), m.group(2).lower()
        if not closing:
            stack.append((name, m.start()))
        elif not stack:
            issues.append(f"The [/{name}] dong truoc khi co the mo [{name}].")
        elif stack[-1][0] != name:
            issues.append(
                f"Long tag cheo sai thu tu: [/{name}] dong trong khi the dang mo la "
                f"[{stack[-1][0]}] — dong theo thu tu nguoc voi thu tu mo "
                f"(vi du [emphasis][slow]...[/slow][/emphasis], khong viet "
                f"[emphasis][slow]...[/emphasis][/slow]).")
            # Assume the close was meant for the top tag, so one crossing
            # does not cascade into a pile of follow-on errors.
            stack.pop()
        else:
            stack.pop()
    for name, _ in stack:
        issues.append(f"The [{name}] mo nhung khong duoc dong.")
    return issues


def check(tagged_text, plain_text):
    issues = []
    lines = tagged_text.splitlines()

    # 1. Tags: allowed only; anything else is forbidden (ElevenLabs / unknown).
    for i, line in enumerate(lines, 1):
        for m in ANY_TAG_RE.finditer(line):
            tag = m.group(0)
            if UNIT_LESS_PAUSE_RE.fullmatch(tag):
                issues.append((i, f"Tag [pause] thieu don vi thoi gian: '{tag}' — chi cho [pause], [pause 500ms] hoac [pause 1.5s] (SKILL.md 3.3)."))
                continue
            if not ALLOWED_TAG_RE.fullmatch(tag):
                issues.append((i, f"Tag KHONG DUOC PHEP: '{tag}' — chi dung lenh Voice Studio (SKILL.md 3.3). Co the la tag kieu ElevenLabs."))
        for m in XML_TAG_RE.finditer(line):
            issues.append((i, f"Tag SSML/XML: '{m.group(0)}'"))

    # 2. Balance + nesting order (shared stack — catches cross-nesting).
    for msg in check_balance(tagged_text):
        issues.append((0, msg))

    # 3. Price + absolutes (same rules as the plain script).
    for i, line in enumerate(lines, 1):
        for pat, label in EXACT_PRICE_PATTERNS:
            for m in pat.finditer(line):
                if is_sales_count(line, m):
                    continue
                if MASKED_RE.search(line[max(0, m.start() - 2):m.end() + 4]):
                    continue
                issues.append((i, f"Gia chinh xac ({label}): '{m.group(0).strip()}'"))
        for pat, label in BANNED_PRICE_PHRASES:
            if pat.search(line):
                issues.append((i, f"Dang gia cam {label}: '{line.strip()}'"))
        low = line.lower()
        for w in ABSOLUTES:
            if w.lower() in low:
                issues.append((i, f"Tu tuyet doi: '{w}'"))

    # 4. Content match: bare voice text must equal the plain script.
    tagged_words = normalize_words(strip_tags(tagged_text))
    plain_words = normalize_words(plain_text)
    match_info = None
    if tagged_words == plain_words:
        match_info = f"Noi dung voice KHOP ban thuong ({len(plain_words)} tu)."
    else:
        # Find first difference for a useful message.
        n = min(len(tagged_words), len(plain_words))
        first_diff = next((k for k in range(n) if tagged_words[k] != plain_words[k]), n)
        issues.append((0, f"Noi dung voice KHAC ban thuong: ban tagged {len(tagged_words)} tu, ban thuong {len(plain_words)} tu. "
                          f"Lech tu vi tri tu thu {first_diff + 1}: tagged='{tagged_words[first_diff] if first_diff < len(tagged_words) else '(het)'}' vs "
                          f"thuong='{plain_words[first_diff] if first_diff < len(plain_words) else '(het)'}'. "
                          f"Ban tagged phai GIU NGUYEN noi dung + so tu cua ban thuong (SKILL.md 3.5)."))
    return issues, match_info


def main():
    ap = argparse.ArgumentParser(description="Kiem tra kich ban da gan lenh (script-tagged.md) so voi ban thuong (script.md).")
    ap.add_argument("tagged", help="File kich ban da gan lenh (script-tagged.md)")
    ap.add_argument("plain", help="File kich ban thuong (script.md)")
    args = ap.parse_args()

    try:
        with open(args.tagged, encoding="utf-8") as f:
            tagged_text = f.read()
        with open(args.plain, encoding="utf-8") as f:
            plain_text = f.read()
    except OSError as e:
        print(f"Loi doc file: {e}", file=sys.stderr)
        return 2

    issues, match_info = check(tagged_text, plain_text)
    print(f"===== KET QUA KIEM TRA: {args.tagged} (doi chieu {args.plain}) =====")
    if match_info:
        print(f"  [✓] {match_info}")
    # Count allowed commands used (informational).
    used = {}
    for m in ANY_TAG_RE.finditer(tagged_text):
        tag = m.group(0).lower()
        used[tag] = used.get(tag, 0) + 1
    if used:
        print("  Lenh cam xuc da dung: " + ", ".join(f"{t} x{n}" for t, n in sorted(used.items())))
    if issues:
        for line_no, msg in issues:
            where = f"dong {line_no}" if line_no else "chung"
            print(f"  [X] ({where}) {msg}")
        print(f"=> KET LUAN: FAIL ({len(issues)} loi) — bat Gemini sua (toi da 2 lan, SKILL.md 11.3).")
        return 1
    print("=> KET LUAN: PASS — kich ban tagged dat (van can kiem tra bang mat: lenh dat dung cho, cam xuc hop noi dung).")
    return 0


if __name__ == "__main__":
    sys.exit(main())

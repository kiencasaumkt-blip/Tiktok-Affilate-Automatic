#!/usr/bin/env python3
"""Check an Antigravity build command before sending — TikTok Shop Affiliate.

Validates a one-shot Antigravity command file (assembled per SKILL.md 6)
before it is sent:
  - Contains prompt v2 (key phrases, verbatim).
  - Contains the TAGGED script (Voice Studio commands present) — not the
    plain script.
  - Contains the Drive folder path + manifest references.
  - Contains the video angle + hero SKU + claim notes.
  - Names model "Neon High" (not "Hydrogen High" as the build model).
  - No exact prices in the pasted voice script (only the MASKED form).
  - No absolute words in the pasted voice script.
  - No instruction to USE Antigravity v4.1 / old prompt (forbidden).
  - No instruction to post to TikTok (Antigravity does not post).
  - No shared conversation: one video = one NEW conversation (using an
    old/shared conversation for a new video is a FAIL).
  - No wrong Voice Studio order: building before Voice Studio is
    installed / health OK is a FAIL (Voice Studio first, health OK,
    then build).

Prices/absolutes are checked ONLY inside the pasted script section
("Kich ban day du" ... "Tinh nang chi tu PDP"), because the command body
legitimately contains reference prices (shortlist, commission estimates),
masked-rule examples (178.000d -> 'chi 1xx ca') and procedural language
("tuan thu tuyet doi", "100% voice"). If no script section is found, the
whole file is checked except lines that are clearly procedural/reference.

Usage:
  python3 check-antigravity-command.py lenh-dung.md

Exit code: 0 = PASS, 1 = FAIL, 2 = input error.
"""

import argparse
import re
import sys

# Prompt v2 — key phrases that must appear verbatim (SKILL.md 6.1).
PROMPT_V2_MARKERS = [
    "Sử dụng Skill Editfortiktok để edit toàn bộ video từ kịch bản và source tôi cung cấp",
    "Sử dụng Remotion để dựng video và Skill Voice Studio để tạo giọng đọc mới theo kịch bản",
    "Tắt hoàn toàn âm thanh gốc của Flow và footage thật",
    "LUT Action 5 cường độ 35%",
    "Tự kiểm chứng toàn bộ video sau khi render",
]

# Voice Studio commands that prove the pasted script is the TAGGED version.
TAGGED_MARKERS = [r"\[pause", r"\[emphasis\]", r"\[slow\]", r"\[fast\]", r"\[laughter\]", r"\[sigh\]"]

ABSOLUTES = [
    "cực kỳ", "cực kì", "số 1", "số một", "100%", "tốt nhất", "cam kết",
    "duy nhất", "hoàn hảo", "rẻ nhất", "xịn nhất", "đỉnh nhất",
    "tuyệt đối", "không thể chê", "vô địch",
]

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
MASKED_RE = re.compile(r"\d\s*x{1,2}\s*cá", re.I)

# Phrases that mean REUSING a conversation for a new video (forbidden —
# each video gets its own NEW conversation, SKILL.md 3). A proper command
# says "conversation riêng / conversation mới", never these.
SHARED_CONVERSATION_PATTERNS = [
    (re.compile(r"dùng chung.*conversation|conversation.*dùng chung", re.I),
     "dùng chung conversation cho nhiều video"),
    (re.compile(r"conversation\s+chung", re.I), "conversation chung"),
    (re.compile(r"conversation cũ", re.I), "dùng conversation cũ cho video mới"),
    (re.compile(r"tiếp tục.*conversation", re.I), "tiếp tục conversation cũ"),
    (re.compile(r"mở lại conversation", re.I), "mở lại conversation cũ"),
    (re.compile(r"quay lại conversation", re.I), "quay lại conversation cũ"),
    (re.compile(r"conversation hiện tại", re.I), "dùng conversation hiện tại cho video mới"),
]

# Phrases that mean building BEFORE Voice Studio is ready (forbidden —
# install Voice Studio FIRST, health OK, THEN build, SKILL.md 4).
# These are direct instructions to skip/reverse the order, so the
# negation guard is NOT applied here ("không cần cài" IS the violation).
WRONG_VOICE_ORDER_PATTERNS = [
    (re.compile(r"dựng (trước|luôn|ngay) khi.*Voice Studio", re.I),
     "dựng trước khi Voice Studio sẵn sàng"),
    (re.compile(r"gửi lệnh dựng trước khi.*Voice Studio", re.I),
     "gửi lệnh dựng trước khi Voice Studio sẵn sàng"),
    (re.compile(r"Voice Studio.*sau khi dựng", re.I),
     "cài Voice Studio sau khi dựng"),
    (re.compile(r"không cần (cài|kiểm tra).*Voice Studio", re.I),
     "bỏ qua bước cài/kiểm tra Voice Studio"),
    (re.compile(r"bỏ qua.*(health|Voice Studio)", re.I),
     "bỏ qua kiểm tra health Voice Studio"),
    (re.compile(r"Voice Studio chưa sẵn sàng.*(vẫn|cứ|dựng)", re.I),
     "dựng khi Voice Studio chưa sẵn sàng"),
    (re.compile(r"dựng (luôn|ngay|trước).*chưa.*Voice Studio", re.I),
     "dựng khi Voice Studio chưa sẵn sàng"),
]
PROCEDURAL_MARKERS = [
    "→", "chờ xác minh", "tham khảo", "quy tắc", "credit", "ví dụ",
    "dạng che", "tuân thủ", "bắt buộc", "một lệnh", "lệnh duy nhất",
    "100% voice", "≈", "hoa hồng",
]

SCRIPT_START_RE = re.compile(r"kịch bản đầy đủ", re.I)
SCRIPT_END_RE = re.compile(r"tính năng chỉ từ pdp|lưu ý claim", re.I)
PLACEHOLDER_RE = re.compile(r"\[voice|điền thực tế|dán voice|chưa dán", re.I)

NEGATION_RE = re.compile(r"(không|khong|đừng|dung|cấm|cam|never)", re.I)


def _is_prohibition(text, match):
    """True if a negation word appears before the match on the SAME line
    (within ~120 chars). The old 25-char window missed compound
    prohibitions such as "Không dùng skill Antigravity v4.1 / prompt cũ",
    where "Không" sits more than 25 chars before the second item
    ("prompt cũ") and the command was wrongly flagged FAIL."""
    line_start = text.rfind("\n", 0, match.start()) + 1
    before = text[max(line_start, match.start() - 120):match.start()].lower()
    return bool(NEGATION_RE.search(before))


def check_script_lines(lines_with_no, issues):
    """Check exact prices / banned price phrasing / absolutes in script lines."""
    for i, line in lines_with_no:
        for pat, label in EXACT_PRICE_PATTERNS:
            for m in pat.finditer(line):
                if MASKED_RE.search(line[max(0, m.start() - 2):m.end() + 4]):
                    continue
                issues.append((i, f"Gia chinh xac trong kich ban ({label}): '{m.group(0).strip()}'"))
        for pat, label in BANNED_PRICE_PHRASES:
            if pat.search(line):
                issues.append((i, f"Dang gia cam trong kich ban {label}: '{line.strip()[:80]}'"))
        low = line.lower()
        for w in ABSOLUTES:
            if w.lower() in low:
                issues.append((i, f"Tu tuyet doi trong kich ban: '{w}'"))


def main():
    ap = argparse.ArgumentParser(description="Kiem tra lenh dung Antigravity truoc khi gui.")
    ap.add_argument("file", help="File .md chua lenh dung da lap")
    args = ap.parse_args()

    try:
        with open(args.file, encoding="utf-8") as f:
            text = f.read()
    except OSError as e:
        print(f"Loi doc file: {e}", file=sys.stderr)
        return 2

    issues = []
    warnings = []
    lines = text.splitlines()

    # 1. Prompt v2 verbatim.
    missing_markers = [m for m in PROMPT_V2_MARKERS if m not in text]
    if missing_markers:
        issues.append(f"Thieu prompt v2 nguyen van — khong thay: {missing_markers[0][:60]}... ({len(missing_markers)}/{len(PROMPT_V2_MARKERS)} cum thieu)")
    else:
        print("  [✓] Prompt v2 co day du (5 cum nhan dien).")

    # 2. Tagged script present (Voice Studio commands) — FAIL if missing.
    #    A command without the TAGGED script means Antigravity would build
    #    from the plain script (wrong voice, no emotion commands).
    if not any(re.search(p, text) for p in TAGGED_MARKERS):
        issues.append("Khong thay lenh cam xuc Voice Studio ([pause]/[emphasis]/[slow]/[fast]/[laughter]/[sigh]) — kich ban dan kem co the la BAN THUONG, khong phai ban tagged. Antigravity can ban tagged (script-tagged.md).")
    else:
        print("  [✓] Co lenh cam xuc Voice Studio — kich ban dan kem la ban tagged.")

    # 3. Drive folder path + manifest references.
    if not re.search(r"video\s+\d{1,2}/\d{1,2}/\d{4}|video\s+\d{1,2}h\d{0,2}", text):
        issues.append("Khong thay duong dan folder Drive (video DD/MM/YYYY / video [gio]) — Antigravity khong biet lay source o dau.")
    else:
        print("  [✓] Co duong dan folder Drive.")
    # The header "Manifest: danh sach file that" alone does not count —
    # the command must list REAL files (clip / tram filenames or a
    # manifest filename), otherwise Antigravity does not know the sources.
    if not re.search(r"flow-canh-|tram-\d|manifest-flow|manifest-tram", text):
        issues.append("Khong thay danh sach file that (flow-canh-... / tram-... / manifest-....md) — Antigravity khong biet file nao la source (chi co tieu de 'Manifest' thi khong du).")
    else:
        print("  [✓] Co danh sach file that (manifest/clip).")

    # 4. Angle + hero SKU + claim notes.
    if "Góc video" not in text and "góc video" not in text:
        warnings.append("Khong thay muc 'Goc video' — Antigravity khong biet goc video cua slot nay (de bi trung goc cu).")
    if "Hero SKU" not in text and "SKU hero" not in text:
        warnings.append("Khong thay 'Hero SKU' — Antigravity khong biet SKU nao la hero (de nham bien the).")

    # 5. Model: Neon High (build) — not Hydrogen High.
    if "Neon High" not in text:
        warnings.append("Khong thay model 'Neon High' — Antigravity dung model Neon High (Hydrogen High la model Gemini viet kich ban, khong phai model Antigravity).")
    if re.search(r"model\s+(Hydrogen High|Gemini 4 Hydrogen High)", text, re.I):
        issues.append("Lenh ghi model Antigravity la 'Hydrogen High' — SAI. Hydrogen High la model Gemini viet kich ban; Antigravity dung 'Neon High'.")

    # 6. Forbidden: instruction to USE Antigravity v4.1 / old prompt.
    #    "KHONG dung v4.1" is a prohibition (correct) — only flag USE instructions.
    for m in re.finditer(r"(Antigravity v4\.1|skill Antigravity|PROMPT\.md|prompt cũ)", text, re.I):
        if _is_prohibition(text, m):
            continue
        issues.append(f"Lenh yeu cau dung skill Antigravity v4.1 / prompt cu ('{m.group(0)}') — CAM dung cho san xuat (chi dung Skill Editfortiktok + Remotion + Voice Studio + prompt v2).")
        break

    # 7. Forbidden: instruction to post to TikTok.
    #    "Khong dang TikTok" is a prohibition (correct) — only flag USE instructions.
    for m in re.finditer(r"(đăng|dang)\s+(TikTok|video|bài|bai)|post\s+(TikTok|video)", text, re.I):
        if _is_prohibition(text, m):
            continue
        issues.append(f"Lenh co yeu cau '{m.group(0)}' — Antigravity KHONG dang TikTok (cong viec cua Antigravity ket thuc o final.mp4).")
        break

    # 8. Prices + absolutes — only inside the pasted script section.

    # 9. Forbidden: shared conversation (one video = one NEW conversation).
    #    "KHONG dung chung conversation" is a prohibition (correct) — only
    #    flag USE instructions.
    for pat, label in SHARED_CONVERSATION_PATTERNS:
        m = pat.search(text)
        if m and not _is_prohibition(text, m):
            issues.append(f"Lenh dung chung conversation ('{m.group(0)}' — {label}) — CAM: moi video 1 conversation Antigravity RIENG (xem SKILL.md muc 3).")
            break
    else:
        print("  [✓] Khong dung chung conversation.")

    # 10. Forbidden: building before Voice Studio is ready.
    for pat, label in WRONG_VOICE_ORDER_PATTERNS:
        m = pat.search(text)
        if m:
            issues.append(f"Lenh dung truoc khi Voice Studio san sang ('{m.group(0)}' — {label}) — CAM: cai Voice Studio TRUOC, health OK roi moi dung (xem SKILL.md muc 4).")
            break
    else:
        print("  [✓] Khong dung truoc khi Voice Studio san sang.")

    start = end = None
    for i, line in enumerate(lines):
        if start is None and SCRIPT_START_RE.search(line):
            start = i
        elif start is not None and SCRIPT_END_RE.search(line):
            end = i
            break
    if start is not None:
        section = lines[start:end if end is not None else len(lines)]
        if any(PLACEHOLDER_RE.search(l) for l in section):
            warnings.append("Kich ban trong lenh van la placeholder ([VOICE...] / DIEN THUC TE) — dan voice tagged THAT vao truoc khi gui.")
        check_script_lines([(start + j + 1, l) for j, l in enumerate(section)], issues)
    else:
        # No script section found — check whole file except procedural/reference lines.
        fallback = [(i + 1, l) for i, l in enumerate(lines)
                    if not any(mk.lower() in l.lower() for mk in PROCEDURAL_MARKERS)]
        check_script_lines(fallback, issues)
        warnings.append("Khong tim thay muc 'Kich ban day du' — khong xac dinh duoc phan kich ban da dan; da kiem tra toan bo lenh (tru dong quy tac/tham khao).")

    print(f"===== KET QUA KIEM TRA: {args.file} =====")
    for w in warnings:
        print(f"  [!] {w}")
    for item in issues:
        if isinstance(item, tuple):
            print(f"  [X] (dong {item[0]}) {item[1]}")
        else:
            print(f"  [X] {item}")
    if issues:
        print(f"=> KET LUAN: FAIL ({len(issues)} loi) — sua lenh truoc khi gui cho Antigravity.")
        return 1
    print("=> KET LUAN: PASS — lenh dung du thanh phan, san sang gui cho Antigravity (van can kiem tra bang mat: voice tagged day du, file that dung).")
    return 0


if __name__ == "__main__":
    sys.exit(main())

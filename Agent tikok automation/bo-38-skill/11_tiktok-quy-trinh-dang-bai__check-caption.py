#!/usr/bin/env python3
"""
check-caption.py — Kiểm tra caption + hashtag trước khi đăng,
theo skill Quy Trình Đăng Bài (caption 2-3 dòng, đúng 5 hashtag,
không hashtag cấm, không giá chính xác, chỉ dùng giá che).

Cách dùng:
    python3 scripts/check-caption.py caption.txt
    echo "caption..." | python3 scripts/check-caption.py -

Kiểm tra:
    1. Caption (phần text, không tính hashtag) có đúng 2-3 dòng không.
       Số dòng ĐẾM THEO DẤU XUỐNG DÒNG (không ước tính theo độ dài
       ký tự — caption 2 dòng dù dài vẫn tính là 2 dòng). Caption
       chỉ 1 dòng là FAIL (skill yêu cầu 2-3 dòng).
    2. Có đúng 5 hashtag.
    3. Không có hashtag cấm (#TikTokShop, #TikTokShop1212,
       #SaleToChotNam).
    4. Không có giá chính xác (58.999, 126k, 58000₫, "chỉ còn hơn 50k",
       "chưa đến 100k", "126 nghìn", ...).
    5. Nếu có nhắc đến giá thì phải ở dạng che ("1xx cá", "5x cá",
       "vài chục nghìn", "mấy chục nghìn").

GIỚI HẠN: script KHÔNG kiểm tra được hashtag tên sản phẩm
(không phân biệt chắc chắn được hashtag nào là tên sản phẩm /
tên shop / tên thương hiệu — ví dụ #mangcom, #denled). Phải kiểm
tra bằng mắt theo skill mục 4 trước khi đăng.

Kết quả: in PASS / FAIL / NOTE cho từng hạng mục và kết luận chung.
Thoát với mã 0 nếu không có FAIL, mã 1 nếu có FAIL.
"""

import re
import sys

# Hashtag cấm (so sánh không phân biệt hoa/thường).
# Lưu ý: #CuocDuaVideoThang11 KHÔNG còn trong danh sách này — chiến dịch
# Cuộc đua video tháng 11 đã kết thúc 30/11/2026 nên không còn cấm.
BANNED_HASHTAGS = {
    "tiktokshop",
    "tiktokshop1212",
    "saletochotnam",
}

# Mẫu giá chính xác (cần cấm).
EXACT_PRICE_PATTERNS = [
    (r"\d{1,3}(?:[.,]\d{3})+(?:\s*₫)?", "số tiền có dấu phân cách nghìn (vd: 58.999, 126,000)"),
    (r"(?<![\d.,])\d+\s*k\b", "số + k (vd: 126k, 58k)"),
    (r"(?<![\d.,])\d+\s*₫", "số + ₫ (vd: 58000₫)"),
    (r"\d+\s*(?:nghìn|ngàn|triệu)\b", "số + nghìn/ngàn/triệu (vd: 126 nghìn)"),
    (r"(?:chỉ còn hơn|chỉ hơn|còn hơn)\s*\d+", "gợi ý giá bằng số thật (vd: chỉ còn hơn 50k)"),
    (r"chưa đến\s*\d+", "chưa đến + số cụ thể (vd: chưa đến 100k)"),
]

# Mẫu giá che hợp lệ.
MASKED_PRICE_PATTERNS = [
    r"\dxx\s*cá",
    r"\dx\s*cá",
    r"vài chục nghìn",
    r"mấy chục nghìn",
]

HASHTAG_RE = re.compile(r"#([\wÀ-ỹ]+)")


def read_caption(source):
    """Đọc caption từ file hoặc stdin ('-')."""
    if source == "-":
        return sys.stdin.read()
    try:
        with open(source, encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        print(f"FAIL: không tìm thấy file: {source}")
        sys.exit(2)
    except OSError as e:
        print(f"FAIL: không đọc được file {source}: {e}")
        sys.exit(2)


def split_body_and_tags(text):
    """Tách caption thành phần text và danh sách hashtag."""
    tags = HASHTAG_RE.findall(text)
    body = HASHTAG_RE.sub(" ", text)
    # Dọn khoảng trắng thừa, giữ lại dấu xuống dòng.
    lines = [ln.strip() for ln in body.splitlines()]
    body_clean = "\n".join(ln for ln in lines if ln)
    return body_clean, tags


def count_lines(body):
    """Đếm số dòng caption THEO DẤU XUỐNG DÒNG.

    Skill chỉ đếm dòng theo dấu xuống dòng — không ước tính theo độ
    dài ký tự (không có quy tắc "70 ký tự/dòng"). Caption 2 dòng dù
    dài bao nhiêu ký tự vẫn tính là 2 dòng.
    """
    return len([ln for ln in body.splitlines() if ln.strip()])


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(2)

    text = read_caption(sys.argv[1]).strip()
    if not text:
        print("FAIL: caption trống.")
        sys.exit(1)

    body, tags = split_body_and_tags(text)
    fails = 0
    notes = 0

    print("Caption cần kiểm tra:")
    print(text)
    print("-" * 60)

    # --- 1. Số dòng caption (đếm theo dấu xuống dòng) ---
    n_lines = count_lines(body)
    if n_lines == 1:
        print(f"[FAIL] Số dòng caption: 1 dòng (yêu cầu 2-3 dòng — "
              f"caption chỉ 1 dòng không đạt)")
        fails += 1
    elif 2 <= n_lines <= 3:
        print(f"[PASS] Số dòng caption: {n_lines} dòng "
              f"(đếm theo dấu xuống dòng; yêu cầu 2-3 dòng)")
    else:
        print(f"[FAIL] Số dòng caption: {n_lines} dòng "
              f"(yêu cầu 2-3 dòng — caption quá dài dòng)")
        fails += 1

    # --- 2. Số hashtag ---
    if len(tags) == 5:
        print(f"[PASS] Số hashtag: 5 (yêu cầu đúng 5)")
    else:
        print(f"[FAIL] Số hashtag: {len(tags)} (yêu cầu đúng 5)")
        fails += 1
    print(f"       Hashtag: {' '.join('#' + t for t in tags) if tags else '(không có)'}")

    # --- 3. Hashtag cấm ---
    banned_found = [t for t in tags if t.lower() in BANNED_HASHTAGS]
    if not banned_found:
        print("[PASS] Hashtag cấm: không có")
    else:
        print(f"[FAIL] Hashtag cấm: {', '.join('#' + t for t in banned_found)}")
        fails += 1
    # Script KHÔNG kiểm tra được hashtag tên sản phẩm — nhắc kiểm tra bằng mắt.
    print("[NOTE] Script KHÔNG kiểm tra được hashtag tên sản phẩm / tên shop / "
          "tên thương hiệu (vd: #mangcom, #denled) — kiểm tra bằng mắt "
          "theo skill mục 4 trước khi đăng.")
    notes += 1

    # --- 4. Giá chính xác ---
    found_exact = []
    for pattern, desc in EXACT_PRICE_PATTERNS:
        for m in re.finditer(pattern, text, flags=re.IGNORECASE):
            found_exact.append((m.group(0), desc))
    if not found_exact:
        print("[PASS] Giá chính xác: không có")
    else:
        print("[FAIL] Giá chính xác (cấm):")
        for val, desc in found_exact:
            print(f"       - '{val}' ({desc})")
        fails += 1

    # --- 5. Dạng giá che (nếu có nhắc đến giá) ---
    mentions_price = bool(re.search(r"giá|cá\b|nghìn|ngàn", text, flags=re.IGNORECASE))
    masked_found = []
    for pattern in MASKED_PRICE_PATTERNS:
        for m in re.finditer(pattern, text, flags=re.IGNORECASE):
            masked_found.append(m.group(0))
    if masked_found:
        print(f"[PASS] Dạng giá che: {', '.join(masked_found)}")
    elif mentions_price:
        print("[NOTE] Caption có nhắc đến giá nhưng không tìm thấy dạng giá che "
              "('1xx cá', '5x cá', 'vài chục nghìn'). Kiểm tra lại.")
        notes += 1
    else:
        print("[PASS] Dạng giá che: caption không nhắc đến giá (không cần giá che)")

    print("-" * 60)
    if fails:
        print(f"KẾT LUẬN: FAIL — {fails} hạng mục không đạt, {notes} ghi chú.")
        print("Sửa caption theo hướng dẫn rồi kiểm tra lại trước khi đăng.")
        sys.exit(1)
    if notes:
        print(f"KẾT LUẬN: PASS với {notes} ghi chú. Caption đạt quy tắc.")
    else:
        print("KẾT LUẬN: PASS — Caption đạt toàn bộ quy tắc.")
    sys.exit(0)


if __name__ == "__main__":
    main()

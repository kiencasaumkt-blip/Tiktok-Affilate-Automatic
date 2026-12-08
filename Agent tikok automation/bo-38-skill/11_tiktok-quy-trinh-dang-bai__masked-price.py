#!/usr/bin/env python3
"""
masked-price.py — Tính dạng giá che từ giá live (VNĐ)
theo quy tắc giá che MASKED v4 trong skill Quy Trình Đăng Bài.

Cách dùng:
    python3 scripts/masked-price.py 58000
    python3 scripts/masked-price.py 126000
    python3 scripts/masked-price.py 98010
    python3 scripts/masked-price.py 99500

Quy tắc:
    - Giá 70.000-99.999  → "vài chục nghìn" (không con số).
      Ranh giới: 99.500₫ vẫn là "vài chục nghìn" (99,5k chưa tới
      100k); 100.000₫ trở lên mới dùng dạng chữ số đầu + "xx".
    - Giá dưới 100.000   → chữ số đầu + "x"   (vd: 58000  → "5x cá")
    - Giá từ 100.000 trở lên → chữ số đầu + "xx" (vd: 126000 → "1xx cá")
    - Giá NGOÀI KHOẢNG 10.000-999.999 → KHÔNG áp dụng được dạng che:
      giá >= 1.000.000 mà viết "1xx cá" gợi ý khoảng 100-199k
      (hiểu lầm lớn); giá < 10.000 mà viết "9x cá" gợi ý khoảng
      90-99k. Hai trường hợp này script báo cảnh báo và thoát lỗi
      (mã 1) — bỏ dòng giá, không viết dạng che nào.

Thoát với mã 0 nếu tính được dạng che, mã 1 nếu giá ngoài khoảng
áp dụng được, mã 2 nếu đầu vào không hợp lệ.
"""

import sys


def masked_price(price):
    """Trả về dạng giá che cho một giá live (VNĐ, số nguyên).

    Trả về None nếu giá ngoài khoảng áp dụng được của dạng che
    (dưới 10.000₫ hoặc từ 1.000.000₫ trở lên) — khi đó không có
    dạng che đúng, phải bỏ dòng giá.
    """
    if not isinstance(price, int) or price <= 0:
        raise ValueError("Giá phải là số nguyên dương (VNĐ).")
    if price < 10000 or price >= 1000000:
        return None
    if 70000 <= price <= 99999:
        return "vài chục nghìn"
    first = str(price)[0]
    if price < 100000:
        return f"{first}x cá"
    return f"{first}xx cá"


def out_of_range_reason(price):
    if price >= 1000000:
        return (f"giá {price:,}₫ >= 1.000.000₫: dạng che \"{str(price)[0]}xx cá\" "
                f"sẽ gợi ý khoảng {str(price)[0]}00-{str(price)[0]}99k — hiểu lầm lớn.")
    return (f"giá {price:,}₫ < 10.000₫: dạng che \"{str(price)[0]}x cá\" "
            f"sẽ gợi ý khoảng {str(price)[0]}0-{str(price)[0]}9k — hiểu lầm lớn.")


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(2)
    raw = sys.argv[1].replace(",", "").replace(".", "").replace("₫", "").strip()
    try:
        price = int(raw)
    except ValueError:
        print(f"FAIL: '{sys.argv[1]}' không phải là số tiền hợp lệ (VNĐ).")
        sys.exit(2)
    if price <= 0:
        print("FAIL: giá phải lớn hơn 0.")
        sys.exit(2)
    masked = masked_price(price)
    if masked is None:
        print(f"CẢNH BÁO: {out_of_range_reason(price)}")
        print("Không áp dụng được dạng giá che — BỎ DÒNG GIÁ, không viết dạng che nào.")
        sys.exit(1)
    print(f"{price} → {masked}")
    # Dạng đầy đủ để dùng trong caption / voice:
    if masked == "vài chục nghìn":
        print(f"Dạng đầy đủ: Giá thì {masked} 🐟")
    else:
        print(f"Dạng đầy đủ: Giá chỉ {masked} 🐟")


if __name__ == "__main__":
    main()

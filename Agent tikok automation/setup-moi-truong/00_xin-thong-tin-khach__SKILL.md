---
name: tiktok-setup-00-xin-thong-tin-khach
description: Bước 00 setup môi trường — ngay đầu setup, xin khách tài khoản TikTok + tài khoản Google + secret key 2FA của Google. Làm đầu tiên, trước mọi bước khác; chưa đủ thông tin thì chưa đăng nhập. Không có bước nền, không đăng nhập Muse. 10 ảnh nhân vật xin ở bước 02, không xin ở bước này.
---

# BƯỚC 00 — XIN THÔNG TIN TỪ KHÁCH

> **Bước đầu tiên của setup. Làm trước mọi bước khác.**
> Bước trước: không có (đây là bước đầu tiên).
> Bước tiếp theo: bước 01 — Đăng nhập TikTok + Google.

## 0.1. Mục tiêu
- Thu thập đủ mọi thông tin đăng nhập cần thiết để setup: tài khoản TikTok, tài khoản Google (1 tài khoản trở lên), secret key 2FA của từng tài khoản Google.
- Ghi lại đúng từng giá trị, đúng tài khoản nào đi với secret key nào — để bước 01 đăng nhập đúng.

## 0.2. Điều kiện đầu vào
- Khách hàng mới bắt đầu setup (chưa làm bước nào).
- Không cần điều kiện gì khác — đây là bước đầu tiên.

## 0.3. Các bước làm
Hỏi khách gửi đủ các thông tin sau trước khi làm bất kỳ bước nào:
1. **Tài khoản TikTok** của khách (tên tài khoản).
2. **Tài khoản Google** của khách — có thể gửi nhiều tài khoản (tối thiểu 1, không giới hạn số lượng).
3. **Mã 2FA của từng tài khoản Google — là secret key** (không phải mã 6 số). Agent sẽ tự tạo mã 6 số từ secret key này qua 2fa.live ở bước 01. Dặn khách gửi secret key (chuỗi ký tự bí mật), không gửi mã 6 số.

### Ghi lại đúng từng giá trị
- Ghi lại đầy đủ: tài khoản TikTok nào, tài khoản Google nào, secret key nào đi với tài khoản Google nào.
- Nhầm secret key giữa các tài khoản là đăng nhập sai ở bước 01.

### Mỗi thông tin dùng để làm gì
| Thông tin | Dùng để làm gì |
|---|---|
| Tài khoản TikTok | Đăng nhập TikTok ở bước 01; kiểm tra đúng tài khoản |
| Tài khoản Google (1+) | Đăng nhập Google ở bước 01; kiểm tra gói ở bước 03; chọn tài khoản gói cao nhất cho Antigravity + Drive; Flow luân phiên các tài khoản này |
| Secret key 2FA của từng tài khoản Google | Agent tự tạo mã 6 số qua 2fa.live để đăng nhập Google ở bước 01 (không hỏi khách mã 6 số) |

## 0.4. Không xin gì ở bước này
- **10 ảnh nhân vật KHÔNG hỏi ở bước này.** 10 ảnh sẽ hỏi **ngay sau khi đăng nhập xong tất cả các tài khoản** (bước 02).
- **Không có bước nền** xin tài khoản/mật khẩu Muse của khách.
- **Không đăng nhập Muse.** Toàn bộ setup chỉ làm việc với tài khoản TikTok + tài khoản Google của khách.
- Không hỏi mã OTP TikTok ở bước này — mã OTP chỉ hỏi khi đăng nhập TikTok ở bước 01 (khách gõ mã vào chat lúc đó).

## 0.5. Cách xác minh xong bước
- Đã có đủ: 1 tài khoản TikTok + ít nhất 1 tài khoản Google + secret key 2FA đi kèm từng tài khoản Google.
- Đã ghi lại đúng từng giá trị, không nhầm secret key giữa các tài khoản.

## 0.6. Lỗi thường gặp
| Lỗi | Cách xử lý |
|---|---|
| Thiếu tài khoản TikTok hoặc thiếu tài khoản Google | Hỏi lại khách cho đủ rồi mới sang bước 01. Không làm tiếp khi chưa có đủ thông tin đăng nhập. |
| Khách gửi mã 6 số thay vì secret key | Dặn lại khách: gửi secret key (chuỗi ký tự bí mật), không gửi mã 6 số. Mã 6 số thay đổi liên tục, không dùng để đăng nhập lại được. |
| Secret key không ghi rõ của tài khoản Google nào | Hỏi lại khách: secret key này của tài khoản Google nào. Không đoán. |

## 0.7. Bước tiếp theo
- Bước 01 — Đăng nhập TikTok + Google (`01_dang-nhap-tiktok-google__SKILL.md`).

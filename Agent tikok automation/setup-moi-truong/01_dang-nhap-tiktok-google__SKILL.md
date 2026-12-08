---
name: tiktok-setup-01-dang-nhap-tiktok-google
description: Bước 01 setup môi trường — đăng nhập TikTok (OTP: khách nhập mã vào chat, agent dùng mã đó) và Google (secret key 2FA → agent tự tạo mã 6 số qua 2fa.live). Chỉ dùng Authenticator TOTP, không tap-Yes/email/SMS; không đăng nhập mới trên trình duyệt chưa có session; kiểm tra đúng tài khoản sau khi đăng nhập.
---

# BƯỚC 01 — ĐĂNG NHẬP TIKTOK + GOOGLE

> Bước trước: bước 00 — Xin thông tin từ khách (phải có đủ tài khoản TikTok + tài khoản Google + secret key 2FA).
> Bước tiếp theo: bước 02 — Xin 10 ảnh nhân vật (ngay sau khi đăng nhập xong).

## 1.1. Mục tiêu
- Đăng nhập đúng tài khoản TikTok và từng tài khoản Google khách đã gửi ở bước 00.
- Sau bước này, mọi tài khoản đều ở trạng thái đã đăng nhập và đã kiểm tra đúng tài khoản.

## 1.2. Điều kiện đầu vào
- Đã có đủ thông tin từ bước 00: tài khoản TikTok + ít nhất 1 tài khoản Google + secret key 2FA của từng tài khoản Google.
- Chưa đủ thông tin thì quay lại bước 00 hỏi lại — không đăng nhập khi chưa đủ.

## 1.3. Đăng nhập TikTok
- Đăng nhập tài khoản TikTok khách đã gửi ở bước 00.
- Khi hệ thống yêu cầu **mã OTP**: agent **hỏi khách nhập mã OTP vào chat**, khách gõ mã vào chat, agent **dùng đúng mã đó để đăng nhập**.
- Không tự tạo mã OTP, không dùng cách xác minh khác để đăng nhập TikTok.

## 1.4. Đăng nhập Google (từng tài khoản)
- Đăng nhập từng tài khoản Google khách đã gửi ở bước 00.
- Mã 2FA Google **là secret key** — agent **tự tạo mã 6 số qua 2fa.live**:
  1. Mở 2fa.live.
  2. Nhập secret key của đúng tài khoản Google đang đăng nhập.
  3. Lấy mã 6 số đang hiện trên 2fa.live, nhập vào ô xác minh của Google.
- **Không hỏi khách mã 6 số.** Không dùng phương pháp xác minh khác (không tap-Yes trên điện thoại, không mã gửi qua email/SMS).

## 1.5. Quy tắc xác minh (bắt buộc)
- Chỉ dùng **Authenticator TOTP** (mã 6 số tạo từ secret key qua 2fa.live) cho Google.
- **Không bao giờ** dùng tap-Yes trên điện thoại, mã gửi qua email, mã gửi qua SMS.
- **Không đăng nhập mới trên trình duyệt chưa có session** — đăng nhập mới trên trình duyệt chưa có session sẽ tự động ping điện thoại khách (xác minh tap-Yes / mã gửi về điện thoại). Dùng trình duyệt đã có session, chuyển tài khoản (switch-account) khi cần, **không đăng xuất** tài khoản đang có.
- Không ghi mật khẩu/mã OTP/mã 2FA của khách vào file, vào skill hay vào bộ nhớ dài hạn. Mã OTP và mã 2FA chỉ dùng ngay trong lượt đăng nhập rồi thôi.

## 1.6. Cách xác minh xong bước
- Kiểm tra tên tài khoản đang đăng nhập **khớp đúng** tài khoản khách đã gửi ở bước 00 (cả TikTok và từng tài khoản Google).
- Sai tài khoản thì đăng nhập lại đúng tài khoản khách đã gửi. Không làm tiếp bước sau khi chưa đúng tài khoản.
- Đã đăng nhập đủ: 1 tài khoản TikTok + toàn bộ tài khoản Google khách đã gửi.

## 1.7. Lỗi thường gặp
| Lỗi | Cách xử lý |
|---|---|
| Mã OTP TikTok khách gõ sai/hết hạn | Hỏi khách gửi lại mã OTP mới, dùng mã mới nhất để đăng nhập. Không dùng mã cũ. |
| Mã 6 số Google nhập sai | Kiểm tra lại secret key có đúng của tài khoản đang đăng nhập không (nhầm secret key giữa các tài khoản là lỗi hay gặp nhất). Tạo lại mã 6 số mới trên 2fa.live (mã thay đổi theo thời gian). |
| Google yêu cầu tap-Yes / mã email / SMS | Không dùng các cách đó. Kiểm tra lại: đang đăng nhập trên trình duyệt đã có session chưa, secret key nhập đúng chưa. Nếu Google vẫn ép xác minh khác thì dừng lại, báo khách. |
| Đăng nhập sai tài khoản | Đăng nhập lại đúng tài khoản khách đã gửi ở bước 00. Dùng switch-account, không sign out. |
| Phiên đăng nhập hết hạn giữa chừng | Báo khách đăng nhập lại. Không tự đăng nhập mới trên trình duyệt chưa có session. |

## 1.8. Bước tiếp theo
- Bước 02 — Xin 10 ảnh nhân vật (`02_xin-anh-nhan-vat__SKILL.md`), làm **ngay sau khi đăng nhập xong** tất cả các tài khoản.

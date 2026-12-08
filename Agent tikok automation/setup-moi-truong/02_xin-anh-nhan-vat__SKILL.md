---
name: tiktok-setup-02-xin-anh-nhan-vat
description: Bước 02 setup môi trường — ngay sau khi đăng nhập xong các tài khoản, yêu cầu khách gửi 10 ảnh nhân vật (nhiều góc); agent tự phân tích giới tính nam/nữ + tên giọng từ ảnh. Bước này chỉ thu thập + phân tích — ảnh lưu lên Drive ở bước 03 (sau khi đã có folder gốc).
---

# BƯỚC 02 — XIN 10 ẢNH NHÂN VẬT

> Bước trước: bước 01 — Đăng nhập TikTok + Google xong (phải đăng nhập xong mới xin ảnh).
> Bước tiếp theo: bước 03 — Kiểm tra gói + tạo folder gốc Drive (ảnh lưu lên Drive ở bước 03).

## 2.1. Mục tiêu
- Thu thập đủ 10 ảnh nhân vật (nhiều góc) từ khách.
- Xác định nhân vật là **nam hay nữ**.
- Agent **tự phân tích tên giọng** từ 10 ảnh nhân vật (không hỏi khách đặt tên giọng) — tên giọng này dùng để đặt tên folder voice-backup ở bước 06.

## 2.2. Điều kiện đầu vào
- Đã đăng nhập xong tất cả các tài khoản (bước 01 xong).
- Chưa đăng nhập xong thì chưa xin ảnh — xin ảnh **ngay sau khi đăng nhập xong**.

## 2.3. Các bước làm
### Xin ảnh
- **Ngay sau khi đăng nhập xong tất cả các tài khoản** (bước 01 xong), yêu cầu khách gửi **10 ảnh nhân vật, nhiều góc**.
- Không để việc xin ảnh sang bước sau — xin luôn ở thời điểm này.
- Nhắc khách gửi đủ 10 ảnh, nhiều góc (không lấy 10 ảnh cùng một góc).

### Phân tích ảnh
- Nhận đủ 10 ảnh trong chat.
- Xác định nhân vật là **nam hay nữ**.
- Agent **tự phân tích tên giọng** từ 10 ảnh nhân vật khách gửi. Không hỏi khách đặt tên giọng, không lấy tên giọng từ khách.
- Ghi lại: giới tính nhân vật + tên giọng đã phân tích (dùng ở bước 06 để đặt tên folder voice-backup).

### Ảnh dùng để làm gì
- Xác định nhân vật là nam hay nữ.
- Agent tự phân tích tên giọng từ ảnh.
- Làm tài sản nhân vật cho video (xem skill Nhân vật + Giọng đọc trong bộ plugin).

## 2.4. CHÚ Ý PHỤ THUỘC — ảnh chỉ LƯU LÊN DRIVE ở bước 03
- Bước này **chỉ thu thập + phân tích** ảnh trong chat.
- Ảnh **chưa lưu lên Drive ở bước này** — vì chưa có folder gốc Drive (folder gốc chỉ tạo ở bước 03).
- Ảnh sẽ được **lưu lên Drive ở bước 03**, vào folder `"nhan-vat"` trong folder gốc `"Tiktok Automation"`, đặt tên `nhan-vat-01.jpg` … `nhan-vat-10.jpg`.
- **Không tự đặt folder lưu ảnh khác.** Chỉ lưu đúng vào folder `"nhan-vat"` ở bước 03.

## 2.5. Cách xác minh xong bước
- Đã nhận đủ **10 ảnh nhân vật**, nhiều góc, trong chat.
- Đã xác định được nhân vật là nam hay nữ.
- Đã phân tích được tên giọng từ ảnh (ghi lại để dùng ở bước 06).

## 2.6. Lỗi thường gặp
| Lỗi | Cách xử lý |
|---|---|
| Chưa đủ 10 ảnh | Nhắc khách gửi đủ 10 ảnh, nhiều góc. Chưa đủ 10 ảnh thì chưa làm tiếp các bước cần nhân vật (tạo folder voice-backup — bước 06). Các bước không cần nhân vật vẫn làm tiếp bình thường. |
| 10 ảnh cùng một góc | Nhắc khách gửi lại các góc khác nhau (nhiều góc) — 10 ảnh cùng một góc thì không phân tích đủ nhân vật. |
| Khách hỏi tên giọng đặt là gì | Không hỏi khách đặt tên giọng — agent tự phân tích tên giọng từ ảnh. |

## 2.7. Bước tiếp theo
- Bước 03 — Kiểm tra gói + tạo folder gốc Drive (`03_kiem-tra-goi-tao-drive__SKILL.md`). Ở bước 03, 10 ảnh này sẽ được lưu lên Drive vào folder `"nhan-vat"`.

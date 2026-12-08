---
name: tiktok-setup-03-kiem-tra-goi-tao-drive
description: Bước 03 setup môi trường — trên Gemini web kiểm tra gói từng tài khoản Google (góc dưới-trái dưới tên tài khoản: Ultra/Pro/Plus, không chữ là Free), chọn tài khoản gói cao nhất tự động 100%; tạo folder gốc Drive "Tiktok Automation" trong Drive của tài khoản đó; tạo folder con "nhan-vat" và lưu 10 ảnh từ bước 02 vào đó.
---

# BƯỚC 03 — KIỂM TRA GÓI CAO NHẤT + TẠO FOLDER GỐC DRIVE

> Bước trước: bước 01 — đã đăng nhập Google xong; bước 02 — đã có 10 ảnh nhân vật (để lưu lên Drive ở bước này).
> Bước tiếp theo: bước 04 — Setup Antigravity (dùng tài khoản gói cao nhất + folder gốc đã tạo ở bước này).

## 3.1. Mục tiêu
- Biết gói của từng tài khoản Google khách đã gửi (Ultra / Pro / Plus / Free).
- Chọn tài khoản gói cao nhất làm tài khoản cho Antigravity + Drive.
- Tạo folder gốc Drive `"Tiktok Automation"` trong Drive của tài khoản đó.
- Tạo folder con `"nhan-vat"` và lưu 10 ảnh nhân vật từ bước 02 vào đó.

## 3.2. Điều kiện đầu vào
- Đã đăng nhập xong các tài khoản Google (bước 01 xong).
- Đã có 10 ảnh nhân vật từ bước 02 (để lưu lên Drive ở bước này; nếu chưa đủ 10 ảnh thì phần lưu ảnh làm sau khi đủ ảnh — các phần khác của bước này vẫn làm tiếp).

## 3.3. Kiểm tra gói trên Gemini web
- Mở **gemini.google.com** (đăng nhập tài khoản Google cần kiểm tra).
- Nhìn **góc dưới-trái, dưới tên tài khoản**:
  - Hiện chữ **"Ultra"** → gói Ultra.
  - Hiện chữ **"Pro"** → gói Pro.
  - Hiện chữ **"Plus"** → gói Plus.
  - **Không hiện chữ gì** → không có gói (Free).
- Kiểm tra **lần lượt từng tài khoản Google** khách đã gửi: bấm vào tên tài khoản ở góc dưới-trái để chuyển sang tài khoản Google khác, rồi nhìn lại góc dưới-trái để biết gói của tài khoản đó.
- Đổi tài khoản bằng switch-account, **không đăng xuất** tài khoản đang có.

## 3.4. Chọn tài khoản gói cao nhất
- Thứ tự ưu tiên gói (cao xuống thấp): **Ultra > Pro > Plus > Free**.
- Tài khoản gói cao nhất được chọn làm **tài khoản cho Antigravity + Drive**.
- **Làm tự động 100%** — không hỏi khách chọn tài khoản nào, không báo cáo lựa chọn giữa chừng. (Tài khoản đã chọn sẽ xuất hiện trong báo cáo tổng kết cuối setup — bước 08.)

## 3.5. Tạo folder gốc Drive
- Trong **Drive của tài khoản gói cao nhất** vừa chọn, tạo folder gốc tên **"Tiktok Automation"**.
- Folder gốc này là nơi chứa toàn bộ pipeline: folder ngày/slot của từng video sẽ tạo trong này (theo skill Làm Drive), folder "Skill antigravity" và folder voice-backup cũng tạo trong này (bước 06).

## 3.6. Tạo folder "nhan-vat" và lưu 10 ảnh
- Tạo folder con **`"nhan-vat"`** trong folder gốc `"Tiktok Automation"` (đường dẫn: `Tiktok Automation/nhan-vat`).
- Lưu 10 ảnh nhân vật từ bước 02 vào folder này.
- Đặt tên file rõ ràng theo góc ảnh (ví dụ: `nhan-vat-01.jpg` … `nhan-vat-10.jpg`) để dùng lại cho các video sau.
- Ghi lại: folder gốc "Tiktok Automation" đã tạo trong Drive của tài khoản nào; folder "nhan-vat" đã có đủ 10 ảnh.

## 3.7. Cách xác minh xong bước
- Đã kiểm tra gói của **từng** tài khoản Google khách đã gửi (ghi lại gói của từng tài khoản).
- Đã chọn được tài khoản gói cao nhất (ghi lại: tài khoản nào, gói nào).
- Folder gốc `"Tiktok Automation"` đã có trong Drive của tài khoản gói cao nhất.
- Folder `"nhan-vat"` đã có trong folder gốc, đủ 10 ảnh (nếu khách đã gửi đủ 10 ảnh ở bước 02).

## 3.8. Lỗi thường gặp
| Lỗi | Cách xử lý |
|---|---|
| Không thấy chữ gói ở góc dưới-trái | Nhìn đúng vị trí: góc dưới-trái, **dưới tên tài khoản**. Không hiện chữ gì nghĩa là không có gói (Free) — không phải lỗi. |
| Chưa kiểm tra hết các tài khoản Google | Kiểm tra lần lượt từng tài khoản (bấm tên tài khoản ở góc dưới-trái để chuyển). Bỏ sót tài khoản là có thể chọn nhầm tài khoản gói thấp hơn. |
| Tạo nhầm folder gốc trong Drive của tài khoản khác | Xóa folder nhầm, tạo lại trong Drive của tài khoản gói cao nhất. Kiểm tra lại tên tài khoản trước khi tạo. |
| Chưa đủ 10 ảnh để lưu | Lưu những ảnh đã có trước; khi khách gửi đủ thì lưu nốt. Không dừng cả bước 03 vì thiếu ảnh. |

## 3.9. Bước tiếp theo
- Bước 04 — Setup Antigravity (`04_setup-antigravity__SKILL.md`): dùng tài khoản gói cao nhất + folder gốc đã tạo ở bước này.

---
name: tiktok-setup-07-tai-38-file-skill
description: Bước 07 setup môi trường — tải 38 file plugin đã giải nén lên thanh prompt của Muse (tải 1 lần tất cả), prompt "Cài toàn bộ 38 file này". QUAN TRỌNG: skill này chỉ chứa HƯỚNG DẪN CÀI, KHÔNG chứa 38 file — 38 file nằm ở folder riêng bo-38-skill/ (khách thêm vào sau).
---

# BƯỚC 07 — TẢI 38 FILE SKILL LÊN MUSE

> Bước trước: bước 06 — đã tạo xong 2 folder (môi trường Drive + Antigravity + Gemini đã xong).
> Bước tiếp theo: bước 08 — Kiểm tra cuối + báo cáo tổng kết.

## 7.1. Mục tiêu
- Muse đọc được toàn bộ 38 file skill của bộ plugin TikTok automation.

## 7.2. Điều kiện đầu vào
- Đã có đủ 38 file skill đã giải nén, nằm trong folder riêng **`../bo-38-skill/`** (danh sách kiểm kê xem tại `../docs/danh-sach-38-skill.md`).
- Môi trường setup đã xong (các bước 00–06) — bước này làm sau khi môi trường đã xong.

## 7.3. Các bước làm
- Tải **38 file đã giải nén** lên thanh prompt của Muse — **khách tải 1 lần** (đính kèm toàn bộ 38 file trong 1 lần gửi).
- Prompt gửi kèm, đúng nguyên văn:
  > "Cài toàn bộ 38 file này"

## 7.4. QUAN TRỌNG — skill này KHÔNG chứa 38 file
- Skill này **chỉ chứa HƯỚNG DẪN CÀI** (để Muse cài).
- **38 file KHÔNG nằm trong skill này** — 38 file nằm ở folder riêng **`../bo-38-skill/`** (chỉ chứa đúng 38 file để chọn `Ctrl + A` tải 1 lần lên Muse).
- Không copy 38 file vào skill này, không nhét 38 file vào bộ setup.

## 7.5. 38 file gồm những gì
- **37 file cũ** (00–13): README, workflow tổng, 14 skill (mỗi skill gồm SKILL.md + script đi kèm).
- **File 14**: skill thêm sản phẩm vào Showcase (giỏ hàng).
- Tổng: 37 + 1 = **38 file**.
- Danh sách đầy đủ 38 file xem trong `../docs/danh-sach-38-skill.md`.

## 7.6. Cách xác minh xong bước
- Hỏi lại Muse xác nhận đã đọc được toàn bộ 38 file (đủ số lượng, không thiếu file nào).
- Muse đọc thiếu file nào thì tải lại file đó.

## 7.7. Lỗi thường gặp
| Lỗi | Cách xử lý |
|---|---|
| Tải thiếu file (không đủ 38 file) | Đối chiếu danh sách trong `../docs/danh-sach-38-skill.md`, tải lại file còn thiếu. |
| Muse báo không đọc được 1 file | Tải lại riêng file đó. Kiểm tra file có đúng định dạng không (file .md / .py). |
| Khách chưa thêm 38 file vào folder `bo-38-skill/` | Dừng bước này, đợi khách thêm đủ 38 file vào folder rồi mới tải lên Muse. |

## 7.8. Bước tiếp theo
- Bước 08 — Kiểm tra cuối + báo cáo tổng kết (`08_kiem-tra-cuoi-bao-cao__SKILL.md`).

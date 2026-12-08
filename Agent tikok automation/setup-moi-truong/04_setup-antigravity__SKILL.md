---
name: tiktok-setup-04-setup-antigravity
description: Bước 04 setup môi trường — Antigravity: đúng 1 tài khoản (tài khoản gói cao nhất), đúng 1 conversation, URL antigravity.google.com/remote, tạo project "Tiktok Automation", import folder Drive gốc, cài 3 skill (Remotion, Voice Studio, Editfortiktok.zip) với prompt nguyên văn; cấp quyền cho phép tất cả, luôn luôn cho phép.
---

# BƯỚC 04 — SETUP ANTIGRAVITY

> Bước trước: bước 03 — đã chọn tài khoản gói cao nhất + đã tạo folder gốc Drive (cần cả hai để setup Antigravity).
> Bước tiếp theo: bước 05 — Cài skill humanizer vào Gemini.

## 4.1. Mục tiêu
- Antigravity có project `"Tiktok Automation"`, đã link đúng folder Drive gốc.
- Antigravity có đúng 1 conversation, đã cài đủ 3 skill (Remotion, Voice Studio, Editfortiktok).
- Quyền Antigravity đã cấp xong (cho phép tất cả, luôn luôn cho phép).

## 4.2. Điều kiện đầu vào
- Đã có tài khoản gói cao nhất (bước 03) — Antigravity dùng **đúng 1 tài khoản** này. Không đổi tài khoản Antigravity giữa chừng.
- Đã có folder gốc Drive `"Tiktok Automation"` (bước 03) — để import vào project.
- Đã có file Editfortiktok.zip (khách gửi lúc setup) — để cài skill Editfortiktok.

## 4.3. Project và conversation
- Mở **https://antigravity.google.com/remote**, đăng nhập bằng **tài khoản gói cao nhất** (đúng 1 tài khoản).
- Tạo project tên **"Tiktok Automation"**.
- **Import folder Drive** "Tiktok Automation" (folder gốc đã tạo ở bước 03) vào project.
- Tạo **đúng 1 conversation** trong project này. (Mỗi video sau này dùng conversation riêng — xem skill Quy trình sản xuất; ở bước setup này chỉ tạo 1 conversation duy nhất.)

## 4.4. Cài 3 skill
- Trong conversation vừa tạo, cài 3 bộ skill sau:
  1. **Remotion** — link: `github.com/remotion-dev/remotion`
  2. **Voice Studio** — link: `hoangngocquanganh.com/skill/voicestudio/`
  3. **Editfortiktok** — gửi file **Editfortiktok.zip** (file khách gửi lúc setup).
- Gửi cả 2 link skill + file Editfortiktok.zip cho Antigravity **cùng với prompt sau, đúng nguyên văn**:
  > "Cài 3 bộ skill này vào antigravity cho tôi, riêng bộ skill editfortiktok thì bạn hãy giải nén ra rồi cài vào nhé."
- **Chú ý:** gửi cả 2 link + file zip + prompt trong **1 lần** (cùng 1 lệnh), không gửi rải rác.

## 4.5. Cấp quyền
- Cấp quyền cho Antigravity: **cho phép tất cả, luôn luôn cho phép, không hỏi khách**. Chọn "luôn luôn cho phép" (always allow) ở mọi hộp thoại quyền Antigravity hiện ra trong lúc setup.

## 4.6. Flow — luân phiên nhiều tài khoản (không setup ở bước này)
- Flow **không cố định 1 tài khoản như Antigravity** — Flow luân phiên nhiều tài khoản Google khách đã gửi (đã đăng nhập ở bước 01) để chia credit.
- Không cần setup gì thêm cho Flow ở bước này — tài khoản Flow lấy từ các tài khoản Google đã đăng nhập ở bước 01.

## 4.7. Cách xác minh xong bước
- Project `"Tiktok Automation"` đã tạo trong Antigravity, đã import đúng folder Drive gốc.
- Đúng 1 conversation đã tạo trong project.
- Antigravity báo đã cài đủ 3 skill (Remotion, Voice Studio, Editfortiktok).
- Quyền đã cấp xong (không còn hộp thoại quyền nào chờ xử lý).

## 4.8. Lỗi thường gặp
| Lỗi | Cách xử lý |
|---|---|
| Antigravity báo thiếu 1 trong 3 skill | Gửi lại đúng link/file của skill còn thiếu, kèm prompt nguyên văn ở mục 4.4. Kiểm tra lại đã gửi cả 2 link + file zip trong 1 lần chưa. |
| Import nhầm folder Drive | Import lại đúng folder gốc "Tiktok Automation" (folder đã tạo ở bước 03). Kiểm tra tên folder trước khi import. |
| Hộp thoại quyền hiện lại nhiều lần | Chọn "luôn luôn cho phép" ở mọi hộp thoại — không chọn "chỉ lần này", không hỏi khách. |
| Đăng nhập Antigravity sai tài khoản | Đăng nhập lại bằng tài khoản gói cao nhất (bước 03). Antigravity dùng đúng 1 tài khoản này. |

## 4.9. Bước tiếp theo
- Bước 05 — Cài skill humanizer vào Gemini (`05_cai-humanizer-gemini__SKILL.md`).

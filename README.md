# TikTok Shop Affiliate — AI Agent Automation Plugin

Bộ plugin tự động hóa toàn bộ quy trình sản xuất và đăng **10 video TikTok Shop Affiliate/ngày** bằng AI Agent (**Muse** + **Gemini** + **Google Flow** + **Antigravity**), từ khâu setup môi trường, chọn sản phẩm win, viết kịch bản, tạo clip, dựng video bằng Remotion/Voice Studio, kiểm duyệt **Final-QC 6 cổng** đến đăng bài gắn giỏ hàng trên TikTok Studio.

> 📂 Toàn bộ mã nguồn & tài liệu nằm trong thư mục **[`Agent tikok automation/`](./Agent%20tikok%20automation/)**.

---

## Luồng hoạt động

```mermaid
flowchart LR
    S["1. Setup môi trường<br/>(setup-moi-truong/ 00→08)"] --> P1["2. Chọn sản phẩm<br/>(Win Index v2 + Lọc cứng)"]
    P1 --> P2["3. Viết kịch bản<br/>(Gemini + Humanizer)"]
    P2 --> P3["4. Tạo clip<br/>(Google Flow + Ảnh SP + Cảnh trám)"]
    P3 --> P4["5. Đồng bộ Drive<br/>(Folder slot chuẩn)"]
    P4 --> P5["6. Dựng video<br/>(Antigravity + Remotion + Voice Studio)"]
    P5 --> P6["7. Final-QC 6 cổng<br/>(Tối đa 2 lượt fix)"]
    P6 -->|ĐẠT| P7["8. Đăng TikTok Studio<br/>(Gắn giỏ hàng + Thông báo)"]
```

---

## Cấu trúc bộ plugin

Xem chi tiết đầy đủ tại [`Agent tikok automation/README.md`](./Agent%20tikok%20automation/README.md):

- **`setup-moi-truong/`** — 9 skill setup môi trường từ bước `00 → 08` (làm 1 lần cho kênh mới).
- **`bo-38-skill/`** — 38 file plugin vận hành (14 skill + workflow tổng + bộ prompt dùng chung + 21 script Python kiểm tra tự động).
- **`external-skills/`** — Link cài skill ngoài (`Humanizer`, `Voice Studio`, `Remotion`) và gói `Editfortiktok.zip`.
- **`docs/`** — Bảng kiểm kê danh sách 38 file skill.

---

## Cài đặt nhanh

1. Tải repo về máy (bấm **Code → Download ZIP** hoặc `git clone https://github.com/kiencasaumkt-blip/Tiktok-Affiliate-Automatic.git`).
2. Mở đọc [`Agent tikok automation/README.md`](./Agent%20tikok%20automation/README.md) và làm theo hướng dẫn từ **Bước 00 → 08** trong `setup-moi-truong/`.

## Bảo mật

- **Không chứa thông tin tài khoản thật** (không email, mật khẩu, tên kênh, secret 2FA hay Drive ID). Mọi thông tin kênh chỉ được nhập khi setup.

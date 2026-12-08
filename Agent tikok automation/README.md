# TikTok Shop Affiliate — AI Agent Automation Plugin Suite

[![Skills](https://img.shields.io/badge/Skills-23%20SKILL.md-blue)](#cấu-trúc-thư-mục)
[![Python Scripts](https://img.shields.io/badge/Validation%20Scripts-21%20Python%20(Stdlib)-green)](#yêu-cầu-hệ-thống)
[![Privacy](https://img.shields.io/badge/Account%20Info-0%20Hardcoded-brightgreen)](#nguyên-tắc-bảo-mật--an-toàn)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

Bộ plugin & quy trình tự động hóa sản xuất và đăng video **TikTok Shop Affiliate** bằng AI Agent (**Muse** + **Gemini** + **Google Flow** + **Antigravity**), thiết kế cho mục tiêu vận hành **10 video/ngày** theo quy trình chuẩn hóa gồm: setup môi trường từ đầu, chọn sản phẩm win, viết kịch bản, tạo clip bằng Flow, dựng video bằng Antigravity (Remotion + Voice Studio + Editfortiktok), kiểm duyệt **Final-QC 6 cổng**, và đăng bài gắn giỏ hàng qua TikTok Studio.

---

## Mục lục

- [Luồng vận hành tổng quan](#luồng-vận-hành-tổng-quan)
- [Cấu trúc thư mục](#cấu-trúc-thư-mục)
- [Hướng dẫn bắt đầu nhanh (Quick Start)](#hướng-dẫn-bắt-đầu-nhanh-quick-start)
- [Chi tiết các thành phần](#chi-tiết-các-thành-phần)
- [Yêu cầu hệ thống](#yêu-cầu-hệ-thống)
- [Nguyên tắc bảo mật & an toàn](#nguyên-tắc-bảo-mật--an-toàn)
- [Giấy phép](#giấy-phép)

---

## Luồng vận hành tổng quan

```mermaid
flowchart LR
    S["1. Setup môi trường<br/>(setup-moi-truong/ 00→08)"] --> P1["2. Chọn sản phẩm<br/>(Win Index + Lọc cứng)"]
    P1 --> P2["3. Viết kịch bản<br/>(Gemini + Humanizer)"]
    P2 --> P3["4. Tạo clip<br/>(Google Flow + Cảnh trám)"]
    P3 --> P4["5. Đồng bộ Drive<br/>(Folder slot chuẩn)"]
    P4 --> P5["6. Dựng video<br/>(Antigravity + Remotion + Voice Studio)"]
    P5 --> P6["7. Final-QC 6 cổng<br/>(Tối đa 2 lượt fix)"]
    P6 -->|ĐẠT| P7["8. Đăng TikTok Studio<br/>(Gắn giỏ hàng + Thông báo)"]
    P6 -->|CHƯA ĐẠT| P5
```

---

## Cấu trúc thư mục

```text
.
├── README.md                        # Tài liệu tổng quan (file này)
├── LICENSE                          # Giấy phép mã nguồn mở (MIT)
├── .gitignore                       # Chặn commit file tạm, cache, log & dữ liệu tài khoản thật
│
├── setup-moi-truong/                # Bộ 9 skill setup môi trường (dùng 1 lần cho mỗi kênh mới)
│   ├── README.md                    # Thứ tự & logic bắt buộc từ bước 00 → 08
│   ├── 00_xin-thong-tin-khach__SKILL.md
│   ├── 01_dang-nhap-tiktok-google__SKILL.md
│   ├── 02_xin-anh-nhan-vat__SKILL.md
│   ├── 03_kiem-tra-goi-tao-drive__SKILL.md
│   ├── 04_setup-antigravity__SKILL.md
│   ├── 05_cai-humanizer-gemini__SKILL.md
│   ├── 06_tao-2-folder__SKILL.md
│   ├── 07_tai-38-file-skill__SKILL.md
│   └── 08_kiem-tra-cuoi-bao-cao__SKILL.md
│
├── bo-38-skill/                     # ĐÚNG 38 file plugin vận hành — Ctrl+A tải 1 lần lên Muse
│   ├── 00_README.md                 # Hướng dẫn chi tiết bộ plugin vận hành
│   ├── 00_workflow-tong.md          # Toàn bộ workflow & quy tắc đã chốt trong 1 file
│   ├── 01_tiktok-lich-dang-san-xuat__SKILL.md
│   ├── 02_tiktok-quy-trinh-san-xuat__*
│   ├── 03_tiktok-chon-san-pham__*
│   ├── ...
│   └── 14_tiktok-them-san-pham-vao-showcase__SKILL.md
│
├── external-skills/                 # Tài nguyên & link cài skill ngoài cho Antigravity và Gemini
│   ├── README.md                    # Link Humanizer, Voice Studio, Remotion & hướng dẫn Editfortiktok
│   └── Editfortiktok.zip            # Skill dựng video cho Antigravity (dùng ở Bước 04 & 06)
│
└── docs/                            # Tài liệu kiểm đếm & tham khảo bổ sung
    └── danh-sach-38-skill.md        # Bảng kiểm kê đầy đủ 38 file trong bo-38-skill/
```

> **Lưu ý thiết kế thư mục `bo-38-skill/`:**
> Thư mục `bo-38-skill/` được giữ **phẳng và chỉ chứa đúng 38 file** theo thiết kế để ở Bước 07 (`07_tai-38-file-skill__SKILL.md`), bạn chỉ cần mở thư mục, nhấn **`Ctrl + A`** và tải 1 lần duy nhất toàn bộ 38 file lên thanh prompt của Muse mà không bị lẫn file thừa.

---

## Hướng dẫn bắt đầu nhanh (Quick Start)

### Bước 1: Tải repository về máy

```bash
git clone https://github.com/<your-username>/<your-repo-name>.git
cd <your-repo-name>
```

Hoặc bấm **Code → Download ZIP** trên GitHub rồi giải nén.

### Bước 2: Setup môi trường cho kênh mới (làm 1 lần duy nhất)

1. Mở đọc [setup-moi-truong/README.md](setup-moi-truong/README.md) để nắm logic thứ tự.
2. Cho AI Agent (Muse) chạy lần lượt từng bước từ **`00` → `08`** trong thư mục [`setup-moi-truong/`](setup-moi-truong/):
   - **Bước 00–03:** Thu thập thông tin đăng nhập, đăng nhập TikTok & Google (TOTP 2FA), thu thập 10 ảnh nhân vật, chọn tài khoản Google gói cao nhất và tạo thư mục gốc `Tiktok Automation` trên Google Drive.
   - **Bước 04–05:** Cài các skill cần thiết cho Antigravity (`Remotion`, `Voice Studio`, `external-skills/Editfortiktok.zip`) và Gemini (`humanizer`) — xem link đầy đủ tại [external-skills/README.md](external-skills/README.md).
   - **Bước 06:** Tạo đồng thời folder `Skill antigravity` (giải nén `Editfortiktok.zip`) và folder `voice-backup-[tên giọng]` trên Drive.
   - **Bước 07:** Mở thư mục [`bo-38-skill/`](bo-38-skill/), chọn toàn bộ **38 file**, đính kèm 1 lần lên thanh prompt của Muse với lệnh:
     > `Cài toàn bộ 38 file này`
   - **Bước 08:** Chạy checklist kiểm tra cuối **11/11 mục** và xuất báo cáo tổng kết.

### Bước 3: Vận hành pipeline hàng ngày

Sau khi setup đạt đủ 11/11 mục, đọc [`bo-38-skill/00_workflow-tong.md`](bo-38-skill/00_workflow-tong.md) và [`bo-38-skill/00_README.md`](bo-38-skill/00_README.md) để chạy sản xuất **10 video/ngày** theo khung giờ đã chốt (bắt đầu từ 23h00 hôm trước, làm slot `0h30` trước).

---

## Chi tiết các thành phần

### 1. Bộ Setup môi trường (`setup-moi-truong/` — 9 skills)

| Bước | File | Mục tiêu |
|---|---|---|
| 00 | `00_xin-thong-tin-khach__SKILL.md` | Xin tài khoản TikTok, tài khoản Google và secret key 2FA |
| 01 | `01_dang-nhap-tiktok-google__SKILL.md` | Đăng nhập TikTok (OTP) và Google (Authenticator TOTP) |
| 02 | `02_xin-anh-nhan-vat__SKILL.md` | Thu thập 10 ảnh nhân vật nhiều góc, xác định giới tính & tên giọng |
| 03 | `03_kiem-tra-goi-tao-drive__SKILL.md` | Chọn tài khoản gói cao nhất, tạo folder Drive gốc & lưu 10 ảnh |
| 04 | `04_setup-antigravity__SKILL.md` | Tạo project Antigravity, link Drive, cài 3 skill & cấp quyền |
| 05 | `05_cai-humanizer-gemini__SKILL.md` | Cài skill `humanizer` vào Gemini |
| 06 | `06_tao-2-folder__SKILL.md` | Tạo folder `Skill antigravity` và `voice-backup-[tên giọng]` |
| 07 | `07_tai-38-file-skill__SKILL.md` | Tải 38 file trong `bo-38-skill/` lên Muse |
| 08 | `08_kiem-tra-cuoi-bao-cao__SKILL.md` | Kiểm tra cuối 11 mục & gửi báo cáo hoàn tất |

### 2. Bộ Plugin vận hành (`bo-38-skill/` — 38 files)

Gồm `00_README.md`, `00_workflow-tong.md`, **14 skill vận hành**, **1 file prompt dùng chung** (`prompts.md`) và **21 script Python** kiểm tra tự động:

| # | Nhóm Skill | Chức năng chính | Script kiểm tra kèm theo |
|---|---|---|---|
| 01 | `tiktok-lich-dang-san-xuat` | Lịch đăng 10 khung giờ/ngày & quy tắc tổng | — |
| 02 | `tiktok-quy-trinh-san-xuat` | Quy trình chi tiết 5 bước từ sản phẩm đến Final-QC | `check-slot-folder.py`, `verify-final.py` |
| 03 | `tiktok-chon-san-pham` | Lọc cứng, Win Index v2, GMV Max & slot Event | `check-product.py`, `win-index.py` |
| 04 | `tiktok-viet-kich-ban` | Viết kịch bản AIDA ~40s, guardrail giá & gắn tag | `check-script.py`, `check-tagged.py` |
| 05 | `tiktok-prompt-gemini-antigravity` | Bộ prompt nguyên văn dùng chung cho Gemini & Antigravity | `prompts.md` |
| 06 | `tiktok-lam-video-flow` | Tạo clip Google Flow + cảnh trám (filler) | `check-flow-clips.py`, `flow-prompt.py` |
| 07 | `tiktok-lam-drive` | Chuẩn hóa cấu trúc thư mục slot & manifest trên Drive | `check-drive-folder.py`, `make-manifest.py` |
| 08 | `tiktok-lam-antigravity` | Dựng video bằng Antigravity (Voice Studio + Remotion + LUT) | `check-antigravity-command.py`, `verify-final.py` |
| 09 | `tiktok-final-qc` | Final-QC v4.1 với 6 cổng kiểm duyệt nghiêm ngặt | `check-final-qc.py` |
| 10 | `tiktok-luu-final-dang-bai` | Đóng gói hồ sơ final, kiểm tra trước đăng & thông báo | `check-final-package.py`, `make-notify.py` |
| 11 | `tiktok-quy-trinh-dang-bai` | Caption 2–3 dòng, đúng 5 hashtag, nhạc, giá che v4 & đăng bài | `check-caption.py`, `masked-price.py` |
| 12 | `tiktok-nhan-vat-giong-doc` | Nhất quán nhân vật cố định & kiểm tra mật độ voice tags | `check-character.py`, `check-voice-tags.py` |
| 13 | `tiktok-chon-nhac-va-van-hanh` | Chọn nhạc remix hot trend không trùng ngày & vận hành | `check-music.py`, `log-music.py` |
| 14 | `tiktok-them-san-pham-vao-showcase` | Thêm sản phẩm vào Showcase (giỏ hàng) trước khi đăng | — |

Xem danh mục kiểm kê từng file tại [docs/danh-sach-38-skill.md](docs/danh-sach-38-skill.md).

### 3. Skill ngoài cho Antigravity & Gemini (`external-skills/`)

Xem hướng dẫn và link cài đặt tại [external-skills/README.md](external-skills/README.md):
- **Gemini:** `humanizer`
- **Antigravity:** `Voice Studio`, `Remotion`, và gói [`Editfortiktok.zip`](external-skills/Editfortiktok.zip)

---

## Yêu cầu hệ thống

- **Python 3.8+** — toàn bộ 21 script chỉ dùng **Python Standard Library** (không cần cài thêm gói `pip`).
- **FFmpeg & FFprobe** — cần có trong `PATH` nếu chạy các script kiểm tra thông số kỹ thuật video (`verify-final.py`, `check-final-qc.py`, `check-final-package.py`, `check-flow-clips.py`).
- **Công cụ vận hành:** Muse (AI Agent), Google Gemini, Google Flow, Google Antigravity, Google Drive, TikTok Studio.

---

## Nguyên tắc bảo mật & an toàn

- **NO ACCOUNT INFO:** Toàn bộ repository **không chứa bất kỳ thông tin tài khoản thật nào** (không email, không mật khẩu, không tên kênh TikTok, không secret key 2FA, không Drive ID, không voice clone ID). Mọi giá trị riêng của người dùng đều để dạng placeholder và chỉ cung cấp lúc setup.
- **An toàn tài khoản là ưu tiên số 1:** Không đăng nhập mới trên trình duyệt chưa có session; không lưu mật khẩu/OTP/2FA vào file hay bộ nhớ dài hạn; mọi claim sản phẩm bám sát đúng từng chữ trên trang sản phẩm (PDP).
- **Chất lượng trên số lượng:** Chỉ đăng video đã đạt **Final-QC 6 cổng** (`ĐẠT — SẴN SÀNG ĐĂNG`), tối đa 2 lượt fix/video.

---

## Giấy phép

Phát hành theo giấy phép [MIT License](LICENSE). Bạn có thể tự do sử dụng, chỉnh sửa và chia sẻ lại cho cộng đồng kèm thông báo bản quyền gốc.

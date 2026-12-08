# External Skills — Antigravity & Gemini

Thư mục này tổng hợp các skill bên ngoài cần cài vào **Gemini** và **Antigravity** trong quá trình setup môi trường (Bước 04, 05, 06).

---

## 1. Skill cài vào Gemini (Bước 05)

| Skill | Link cài đặt | Mục đích |
|---|---|---|
| **Humanizer** | https://github.com/blader/humanizer | Giúp Gemini viết kịch bản TikTok tự nhiên, tránh văn phong AI máy móc |

> Xem hướng dẫn chi tiết tại [`../setup-moi-truong/05_cai-humanizer-gemini__SKILL.md`](../setup-moi-truong/05_cai-humanizer-gemini__SKILL.md).

---

## 2. Bộ 3 Skill cài vào Antigravity (Bước 04 & Bước 06)

| # | Skill | Nguồn cài đặt | Mục đích |
|---|---|---|---|
| 1 | **Remotion** | https://github.com/remotion-dev/remotion | Dựng timeline video programmatic bằng React/Remotion |
| 2 | **Voice Studio** | https://hoangngocquanganh.com/skill/voicestudio/ | Tạo giọng đọc tiếng Việt theo voice clone & tag cảm xúc |
| 3 | **Editfortiktok** | [`Editfortiktok.zip`](Editfortiktok.zip) (có sẵn trong thư mục này) | Quy chuẩn dựng TikTok: Text preset (Highlight + Subtitle + Stroke + Shadow), LUT Action 5 cường độ 35%, chuẩn export H.264 1080×1920 30fps |

### Nội dung bên trong `Editfortiktok.zip`

- `SKILL.md` — Hướng dẫn tổng thể skill Editfortiktok
- `RUN.md` — Lệnh chạy trực tiếp trong Antigravity
- `STYLE.md` — Chuẩn dựng video (Voice Studio script-first, LUT Action 5 35%, Export)
- `TEXT-PRESET.md` — Quy chuẩn căn giữa, font, màu, Stroke & Shadow cho Highlight/Subtitle
- `Action 5.cube` & `Action5-35.cube` — File 3D LUT màu gốc và bản pha 35%
- `blend_lut.py` — Script Python pha cường độ LUT theo tỷ lệ tùy chỉnh
- `reference.jpg` & `video-reference.jpg` — Ảnh mẫu bố cục text
- `openai.yaml` — Metadata hiển thị skill

### Prompt cài đặt nguyên văn cho Antigravity (Bước 04)

Gửi **cả 2 link** (Remotion + Voice Studio) cùng file **`Editfortiktok.zip`** trong **1 lần duy nhất** kèm prompt:

```text
Cài 3 bộ skill này vào antigravity cho tôi, riêng bộ skill editfortiktok thì bạn hãy giải nén ra rồi cài vào nhé.
```

> Lưu ý Bước 06: Ngoài việc gửi `Editfortiktok.zip` cho Antigravity cài, cần giải nén toàn bộ nội dung file zip này vào thư mục `Skill antigravity` trên Google Drive (xem [`../setup-moi-truong/06_tao-2-folder__SKILL.md`](../setup-moi-truong/06_tao-2-folder__SKILL.md)).

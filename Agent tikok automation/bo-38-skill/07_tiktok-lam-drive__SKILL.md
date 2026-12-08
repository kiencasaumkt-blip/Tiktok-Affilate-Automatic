---
name: tiktok-lam-drive
description: Làm việc với Drive trong pipeline TikTok Shop Affiliate — tạo folder ngày/slot, đặt tên file, upload lên Drive, tải về xác minh, bàn giao cho Antigravity (mỗi video một conversation riêng, Voice Studio trước). Dùng khi cần lưu trữ, tổ chức và bàn giao tài sản video (kịch bản, clip Flow, cảnh trám, final, QC). Đầu ra: folder slot đầy đủ trên Drive + manifest-flow.md + manifest-tram.md, sẵn sàng cho Antigravity dựng video.
---

# LÀM DRIVE — TikTok Shop Affiliate

> **Skill này là bước "Lưu trữ & Bàn giao" trong Quy trình sản xuất (làm video).**
> Drive là nơi duy nhất Antigravity lấy được tài sản video — clip Flow, kịch bản, cảnh trám đều phải qua folder slot trên Drive thì Antigravity mới dùng được.
> Chỉ làm theo workflow mới nhất. Workflow cũ (lưu file rời rạc, tên file tùy ý, gửi clip qua URL) đã bị thay thế hoàn toàn — không dùng nữa.
> Skill này KHÔNG chứa bất kỳ thông tin tài khoản nào của khách hàng (không tên tài khoản TikTok, không email Google, không mật khẩu, không voice clone, không nhân vật, không Drive). Các giá trị thuộc về tài khoản được liệt kê ở mục 14 — lấy từ khách hàng lúc setup, không có sẵn trong skill.

---

## 0. Mục đích và vị trí trong workflow

### 0.1. Drive làm gì trong pipeline
- **Drive là kho tài sản duy nhất của pipeline.** Mọi tài sản của một video (kịch bản, clip Flow, cảnh trám, final, QC) đều lưu trong **folder slot** của video đó trên Drive.
- **Drive là cầu nối sang Antigravity.** Antigravity không tự tải clip Flow được (trình duyệt của nó không đăng nhập tài khoản Google, gặp lỗi 403) — clip phải nằm trong folder slot trên Drive thì Antigravity mới lấy được.
- **Drive là bằng chứng.** Manifest (SHA256, kích thước, thời lượng) lưu trên Drive là bằng chứng file đã upload đúng, không lỗi, không nhầm bản.

### 0.2. Khi nào làm việc với Drive
| Thời điểm | Việc làm trên Drive |
|---|---|
| **Đầu lượt sản xuất (23:00 hôm trước)** | Tạo folder ngày mới (nếu chưa có) |
| **Mỗi video, Phần 1** | Tạo folder slot → upload kịch bản, ảnh hero, PDP, storyboard, manifest |
| **Mỗi video, sau Flow** | Upload clip Flow đã duyệt + manifest-flow.md |
| **Mỗi video, sau tìm trám** | Upload cảnh trám + manifest-tram.md vào subfolder `canh-tram` |
| **Mỗi video, Phần 2** | Antigravity lấy tài sản từ folder slot → dựng video |
| **Mỗi video, sau Antigravity** | Upload final.mp4 + phiếu QC vào folder slot |
| **Khi cần lấy file về** | Tải file từ Drive về máy local (xem mục 6) |

### 0.3. Nguyên tắc làm việc với Drive
- **Một ngày = một folder ngày. Một video = một folder slot.** Không trộn video này vào folder video khác, không lưu file rời ngoài folder slot.
- **Tên folder + tên file theo đúng quy ước** (mục 2–3) — không đặt tên tùy ý, không thêm hậu tố ngày/giờ vào tên folder slot.
- **Upload file nào thì xác minh file đó** (mục 5.4) — không tin vào báo cáo "đã upload xong" của trình duyệt.
- **Không gửi clip qua URL** — Antigravity không tải được qua URL (lỗi 403). Phải upload file thật lên Drive.
- **Không xóa file trên Drive khi chưa hỏi** — file trên Drive là tài sản duy nhất của video (bản local có thể mất). Xóa nhầm là mất video.

---

## 1. Cấu trúc Drive — tổng quan

```
folder gốc trên Drive (lấy từ khách hàng lúc setup)
│
├── video DD/MM/YYYY                      ← folder ngày (mục 2.2)
│   ├── video 0h30                        ← folder slot (mục 2.3)
│   │   ├── script.md
│   │   ├── script-tagged.md
│   │   ├── product.md
│   │   ├── hero-[sku].png
│   │   ├── storyboard-[sku].md
│   │   ├── flow-canh-C1-v01.mp4
│   │   ├── ... (C2–C8)
│   │   ├── manifest-flow.md
│   │   ├── final.mp4                     (sau Antigravity)
│   │   ├── phieu-qc.md                   (sau Final-QC)
│   │   └── canh-tram/                    ← subfolder cảnh trám
│   │       ├── tram-01.mp4
│   │       ├── tram-02.mp4
│   │       └── manifest-tram.md
│   ├── video 2h30
│   ├── video 6h30
│   ├── ... (8 slot còn lại)
│   └── video 22h30
│
├── video DD/MM/YYYY                      ← folder ngày hôm sau
│   └── ...
│
└── voice-backup-[tên giọng]              ← folder backup giọng (mục 10)
    ├── ref-audio.mp3                     (đoạn giọng mẫu)
    ├── ref-text.txt                      (văn bản của đoạn mẫu)
    └── profile-info.md                   (tên/ID profile giọng)
```

### 1.1. Quy tắc cấu trúc
- **Folder gốc** chứa các folder ngày + folder backup giọng. Không lưu file video trực tiếp ở folder gốc.
- **Folder ngày** chứa đúng 10 folder slot (10 video của ngày đó). Không lưu file trực tiếp ở folder ngày (trừ khi là file tổng hợp của ngày, ví dụ: bảng tổng kết ngày — nếu có thì ghi rõ trong tên file).
- **Folder slot** chứa tất cả tài sản của 1 video. Không tạo subfolder khác ngoài `canh-tram` (trừ khi có lý do đặc biệt và đã ghi vào manifest).
- **Subfolder `canh-tram`** chỉ chứa clip trám + manifest-tram.md. Không lưu clip Flow hay kịch bản trong `canh-tram`.

---

## 2. Đặt tên folder — quy ước bắt buộc

### 2.1. Folder gốc
- Tên folder gốc lấy từ khách hàng lúc setup (xem mục 14) — **không tự đặt tên khác**.
- Folder gốc là nơi chứa mọi folder ngày. Không tạo folder ngày ở ngoài folder gốc.

### 2.2. Folder ngày — `video DD/MM/YYYY`
- **Định dạng:** `video DD/MM/YYYY` — ngày đăng video, không phải ngày sản xuất.
  - Ví dụ: video đăng ngày 07/12/2026 → folder `video 07/12/2026`.
  - Sản xuất bắt đầu 23:00 ngày 06/12 nhưng video đăng ngày 07/12 → folder ngày là `video 07/12/2026` (ngày đăng, không phải ngày sản xuất).
- **Ngày/tháng có số 0 ở đầu nếu là số 1 chữ số:** `video 07/12/2026` (không viết `video 7/12/2026`).
- **Không thêm hậu tố** (không "video 07/12/2026 - mới", không "video 07/12/2026 (2)").
- **Một ngày chỉ có 1 folder ngày** — nếu folder ngày đã có thì dùng lại, không tạo folder trùng (Drive cho phép trùng tên — phải kiểm tra kỹ trước khi tạo).

### 2.3. Folder slot — `video [giờ]`
- **Định dạng:** `video [giờ]` — giờ đăng theo lịch (không có phút nếu phút = 00).
  - Ví dụ: `video 0h30`, `video 2h30`, `video 6h30`, `video 8h30`, `video 11h30`, `video 13h`, `video 15h30`, `video 18h30`, `video 20h30`, `video 22h30`.
  - Giờ chẵn (13h, không phải 13h00): viết `video 13h` (không viết `video 13h00`).
  - Giờ có phút 30: viết `video 0h30` (không viết `video 0:30`, không viết `video 00h30`).
- **Không thêm hậu tố** — không "video 0h30 - Mooekiss", không "video 0h30 (2)", không "video 0h30 - mới". Tên sản phẩm ghi trong `product.md` và `manifest-flow.md`, không ghi trong tên folder.
- **Một slot chỉ có 1 folder slot** — nếu folder slot đã có thì dùng lại, không tạo folder trùng.
- **Thứ tự slot trong folder ngày:** sắp xếp theo giờ đăng (0h30 → 2h30 → 6h30 → 8h30 → 11h30 → 13h → 15h30 → 18h30 → 20h30 → 22h30).

### 2.4. Subfolder `canh-tram`
- **Tên cố định:** `canh-tram` (không đổi, không thêm hậu tố).
- Nằm trong folder slot (không nằm ở folder ngày hay folder gốc).

### 2.5. Folder backup giọng — `voice-backup-[tên giọng]`
- **Định dạng:** `voice-backup-[tên giọng]` — tên giọng lấy từ khách hàng lúc setup.
- Nằm ở **folder gốc** (không nằm trong folder ngày hay folder slot).
- Xem chi tiết ở mục 10.
- **Thời điểm tạo (quyết định của khách):** folder này được tạo **SAU khi setup môi trường xong** (lúc lần đầu cần lưu backup giọng) — **không** tạo trong bước setup môi trường. Folder **`Skill antigravity`** thì tạo **TRONG bước setup môi trường** (xem mục 10.3).

---

## 3. Đặt tên file — quy ước bắt buộc

### 3.1. Bảng tên file

| File | Tên | Ghi chú |
|---|---|---|
| Kịch bản thường | `script.md` | Bản thường — cho Flow |
| Kịch bản tagged | `script-tagged.md` | Bản đã gắn lệnh cảm xúc — cho Antigravity |
| Thông tin sản phẩm | `product.md` | Tên, Product ID, SKU hero, giá, rating, shop, hoa hồng, tính năng PDP |
| Ảnh hero | `hero-[sku].png` (hoặc `.jpg` / `.webp` tùy nguồn) | `[sku]` = mã SKU hero (ví dụ: `hero-1729428602809321825.png`). Giữ đúng định dạng gốc (không đổi .webp thành .png) |
| Storyboard | `storyboard-[sku].md` | **BẢNG** scaffold cảnh (không phải ảnh composite nhiều ô) |
| Clip Flow | `flow-canh-C[N]-v[NN].mp4` | `[N]` = số cảnh (1–8), `[NN]` = số phiên bản (01, 02, 03...). Ví dụ: `flow-canh-C1-v01.mp4`, `flow-canh-C6-v02.mp4` |
| Manifest Flow | `manifest-flow.md` | Ghi job ID, credit, thông số clip, SHA256, cờ (xem mục 8.1) |
| Clip trám | `tram-[NN].mp4` | `[NN]` = số thứ tự (01, 02, 03...). Ví dụ: `tram-01.mp4` |
| Manifest trám | `manifest-tram.md` | Ghi nguồn, cảnh, đoạn dùng được, quyền sử dụng (xem mục 8.2) |
| Video final | `final.mp4` | Video cuối từ Antigravity (bản đầu tiên) |
| Video final đã sửa | `final_v02.mp4` | Bản sửa sau Final-QC (v02, v03... nếu sửa nhiều lần) |
| Phiếu QC | `phieu-qc.md` | Kết quả Final-QC (6 cổng, lỗi, số lượt fix) |
| Phụ đề SRT | `final.srt` | SRT từ ASR có timestamp — bằng chứng đồng bộ giọng-hình (cổng 5 Final-QC) |
| Bảng đồng bộ | `bang-dong-bo.md` | Đối chiếu từng câu thoại với khung hình (cổng 5 Final-QC) |

### 3.2. Quy tắc đặt tên file
- **Không thêm ngày/giờ vào tên file** — ngày/giờ đã có trong tên folder (folder ngày + folder slot). Ví dụ: không đặt `script-07-12.md`, chỉ đặt `script.md`.
- **Không thêm tên sản phẩm vào tên file** (trừ `hero-[sku]` và `storyboard-[sku]` — 2 file này cần SKU để phân biệt khi có nhiều sản phẩm trong cùng folder).
- **Phiên bản clip Flow:** `v01` = lần tạo đầu, `v02` = tạo lại lần 1, `v03` = tạo lại lần 2. **Chỉ giữ bản đã duyệt** — bản đã loại (v01 sai hero) thì xóa, không lưu (tránh nhầm bản khi Antigravity lấy clip).
- **Phiên bản final:** `final.mp4` = bản đầu, `final_v02.mp4` = bản sửa lần 1, `final_v03.mp4` = bản sửa lần 2. **Không ghi đè `final.mp4`** khi có bản sửa — giữ cả 2 bản (để đối chiếu khi QC).
- **Không dùng ký tự đặc biệt trong tên file** (không dấu tiếng Việt có dấu trong tên file kỹ thuật — dùng tên không dấu cho file .mp4/.md; nội dung trong file thì viết tiếng Việt có dấu bình thường).
- **Tên file viết thường** (không viết hoa) — trừ khi là tên riêng trong `[sku]`.

### 3.3. File nào ở đâu
| Vị trí | File |
|---|---|
| **Gốc folder slot** | `script.md`, `script-tagged.md`, `product.md`, `hero-[sku].png`, `storyboard-[sku].md`, `flow-canh-C[N]-v[NN].mp4`, `manifest-flow.md`, `final.mp4`, `final_v02.mp4`, `phieu-qc.md`, `final.srt`, `bang-dong-bo.md` |
| **Subfolder `canh-tram`** | `tram-[NN].mp4`, `manifest-tram.md` |
| **Folder gốc** | Folder backup giọng `voice-backup-[tên giọng]` (mục 10) |

---

## 4. Tạo folder — khi nào, ai tạo, tạo như thế nào

### 4.1. Tạo folder ngày
- **Khi nào:** đầu lượt sản xuất (23:00 hôm trước), trước khi làm video đầu tiên của ngày.
- **Ai tạo:** browser task làm phần chuẩn bị (hoặc người làm video đầu tiên trong ngày).
- **Cách tạo:**
  1. Mở folder gốc trên Drive.
  2. Kiểm tra folder ngày đã có chưa (tìm `video DD/MM/YYYY` — **tìm kỹ, Drive cho phép trùng tên**).
  3. Nếu chưa có thì tạo mới với tên đúng định dạng (mục 2.2).
  4. **Ghi ID folder ngày** vào file theo dõi của lượt sản xuất (để các task sau dùng lại, không phải tìm lại).
- **Nếu folder ngày đã có:** dùng lại, không tạo mới. Kiểm tra folder đã có đủ 10 folder slot chưa (nếu chưa thì tạo slot còn thiếu).

### 4.2. Tạo folder slot
- **Khi nào:** khi bắt đầu làm video cho slot đó (Phần 1 — cùng với pre-flight + Gemini).
- **Ai tạo:** browser task làm video đó.
- **Cách tạo:**
  1. Mở folder ngày trên Drive.
  2. Kiểm tra folder slot đã có chưa (tìm `video [giờ]` — **tìm kỹ, Drive cho phép trùng tên**).
  3. Nếu chưa có thì tạo mới với tên đúng định dạng (mục 2.3).
  4. Tạo subfolder `canh-tram` trong folder slot (tạo luôn từ đầu, kể cả khi chưa có clip trám — để sẵn chỗ).
  5. **Ghi ID folder slot** vào file theo dõi của video (để task Phần 2 dùng lại).
- **Nếu folder slot đã có:** dùng lại, không tạo mới. Kiểm tra subfolder `canh-tram` đã có chưa (nếu chưa thì tạo).

### 4.3. Tạo folder backup giọng
- **Khi nào:** sau khi setup môi trường xong, lúc lần đầu cần backup giọng (xem mục 10.3).
- **Cách tạo:** tạo folder `voice-backup-[tên giọng]` ở **folder gốc** (không trong folder ngày/slot).
- **Ghi ID folder** vào file theo dõi (để các video sau dùng chung backup).

### 4.4. Quy tắc tạo folder
- **Kiểm tra trùng tên trước khi tạo** — Drive cho phép 2 folder cùng tên trong cùng folder cha. Tạo trùng là lỗi khó phát hiện (file upload vào folder nào cũng được, Antigravity không biết lấy folder nào).
- **Tạo folder xong thì ghi ID ngay** — ID folder là cách duy nhất phân biệt 2 folder trùng tên. Ghi ID vào file theo dõi của lượt sản xuất / video.
- **Không tạo folder thừa** — chỉ tạo folder ngày/slot/canh-tram/backup giọng theo cấu trúc mục 1. Không tạo folder "tạm", "test", "backup" linh tinh trong folder gốc.

---

## 5. Upload file lên Drive — quy tắc quan trọng nhất

### 5.1. Quy tắc file-grant (BẮT BUỘC — lỗi hay gặp nhất)
- **Trình duyệt chỉ upload được file đã cấp rõ ràng qua tham số `files`** (file trên máy local, đã cấp trước khi task chạy).
- **File mà trình duyệt tự tải về (clip Flow, PDF, ảnh) thì Drive TỪ CHỐI** — báo lỗi "không phải file đã cấp cho task".
- **Cách upload đúng:**
  1. Tải file về máy local trước (xem mục 6 — tải từ Flow / từ nguồn khác về máy).
  2. Xác minh file trên máy local (kích thước + SHA256 + ffprobe — xem mục 6.3).
  3. **Cấp file local cho trình duyệt qua `files`** (liệt kê rõ từng file + mục đích upload).
  4. Trình duyệt upload file đã cấp lên folder slot trên Drive.
  5. **Xác minh sau khi upload** (mục 5.4).
- **Không upload file trình duyệt tự tải** — nếu file chưa có trên máy local thì tải về máy trước, rồi cấp lại cho trình duyệt. Không cố upload file trình duyệt tự tải (sẽ bị từ chối, tốn thời gian).
- Quy tắc này áp dụng cho **cả Google Drive và TikTok Studio** (cả 2 đều từ chối file trình duyệt tự tải).

### 5.2. Upload file .md — Drive web không tạo được file .md
- **Drive web không tạo được file .md trực tiếp** (không có nút "tạo file .md").
- **Cách tạo file .md trên Drive:** tạo **Google Tài liệu (Google Docs)** đặt tên `.md` (ví dụ: tạo Google Doc tên `script.md`, dán nội dung vào).
  - Google Docs tên `.md` vẫn mở được, đọc được, Antigravity vẫn đọc được nội dung.
  - **Ghi ID Google Doc** vào file theo dõi (để tìm lại — Google Doc tên `.md` không hiện icon .md, khó tìm bằng mắt).
- **Cách khác (ưu tiên khi có thể):** upload file .md từ máy local qua file-grant (mục 5.1) — file .md trên máy local upload lên Drive sẽ giữ nguyên định dạng .md (không bị đổi thành Google Doc).
- **Khi nào dùng cách nào:**
  - File .md đã có sẵn trên máy local (script.md, manifest đã viết sẵn) → **upload từ máy local** (giữ nguyên .md).
  - File .md cần tạo mới trên Drive (chưa có trên máy local) → **tạo Google Doc tên .md** (nhanh, không cần tải về máy rồi upload lại).

### 5.3. Upload file video (clip Flow, cảnh trám, final)
- **Chỉ upload clip đã duyệt** (clip Flow đã qua kiểm tra mục 10 của skill Flow; cảnh trám đã qua kiểm tra quyền mục 12 của skill Flow).
- **Upload từng file, kiểm tra từng file** — không upload 8 clip cùng lúc rồi kiểm tra sau (nếu 1 clip lỗi thì không biết clip nào).
- **Đặt tên file đúng trước khi upload** (mục 3.1) — đổi tên trên máy local trước, rồi mới upload (không đổi tên trên Drive sau khi upload — dễ nhầm).
- **Clip Flow lớn (~10–30 MB/clip):** upload có thể mất vài phút/clip. Chờ upload xong hẳn rồi mới upload clip tiếp theo (không upload chồng chéo).
- **Nếu upload bị lỗi giữa chừng:** kiểm tra file trên Drive đã có chưa (có thể file đã lên một phần) → xóa bản lỗi trên Drive → upload lại từ đầu.

### 5.4. Xác minh sau khi upload (bắt buộc)
Sau khi upload xong, **mở folder slot trên Drive và kiểm tra:**
| Kiểm tra | Cách làm | Đạt khi... |
|---|---|---|
| **Đủ file** | Đếm file trong folder slot | Đủ file theo checklist mục 7 (script, clip, manifest, trám...) |
| **Đúng tên** | Đọc tên từng file | Tên file đúng quy ước mục 3 (không sai chính tả, không thừa hậu tố) |
| **Đúng kích thước** | Xem kích thước file trên Drive | Kích thước khớp với file local (sai số nhỏ do Drive làm tròn — chênh lệch lớn thì file lỗi) |
| **Mở được file** | Mở thử 1–2 file (đặc biệt là clip video) | File mở được, xem được, không lỗi |
| **Đúng folder** | Kiểm tra đường dẫn (folder ngày → folder slot) | File nằm đúng folder slot (không nằm ở folder ngày hay folder gốc) |

- **Không tin vào báo cáo "đã upload xong" của trình duyệt** — chỉ tin vào kiểm tra trực tiếp trên Drive (mở folder, đếm file, xem kích thước).
- **Ghi kết quả xác minh vào manifest** (ngày/giờ upload, ai upload, file nào đã xác minh).

### 5.5. Upload final.mp4 + phiếu QC (sau Antigravity)
- Sau khi Antigravity dựng xong video và Final-QC đạt, **upload final.mp4 vào folder slot** (cùng cách upload mục 5.1–5.3).
- **Không ghi đè `final.mp4`** khi có bản sửa — bản sửa lưu thành `final_v02.mp4` (mục 3.2).
- Upload **phiếu QC** (`phieu-qc.md`) cùng lúc với final (để biết final nào đã qua QC, lỗi gì, fix bao nhiêu lần).
- Upload **SRT** (`final.srt`) và **bảng đồng bộ** (`bang-dong-bo.md`) cùng lúc với final + phiếu QC — 2 file này là kết quả Final-QC (bằng chứng đồng bộ giọng-hình, cổng 5 — xem skill Final-QC).
- **Xác minh final trên Drive** (mục 5.4) trước khi đăng — final trên Drive là bản sẽ đăng (không đăng bản local chưa upload).

---

## 6. Tải file từ Drive về máy — khi cần lấy file về

### 6.1. Khi nào cần tải từ Drive về
- Lấy clip Flow về máy để kiểm tra (ffprobe + SHA256) trước khi upload lại / trước khi đăng.
- Lấy final.mp4 về máy để kiểm tra Final-QC (ffprobe, xem video, đọc ASR).
- Lấy kịch bản / manifest về máy để đọc / đối chiếu.
- Lấy file backup giọng về máy để nạp lại giọng trong Antigravity.

### 6.2. Cách tải — mở preview trong tab mới
- **Drive hay không lưu file xuống máy** (trình duyệt báo đã tải nhưng file không có trên máy, hoặc file 0 byte).
- **Cách khắc phục đã xác minh:**
  1. Mở file trên Drive (bấm vào file để xem preview).
  2. Mở preview trong **tab hoàn toàn mới** (mở link preview ở tab mới, không dùng tab cũ).
  3. Trong tab mới, bấm **"Tải xuống"**.
  4. Chờ tải xong, kiểm tra file trên máy (mục 6.3).
- **Không bấm tải nhiều lần liên tiếp** — mỗi lần bấm tải tạo 1 file mới (dễ trùng file, khó biết file nào mới nhất).

### 6.3. Xác minh file sau khi tải (bắt buộc)
| Kiểm tra | Cách làm | Đạt khi... |
|---|---|---|
| **File có trên máy** | `ls -la` thư mục tải về | File có, kích thước > 0 |
| **Kích thước khớp** | So sánh với kích thước trên Drive | Khớp (sai số nhỏ do làm tròn) |
| **SHA256 khớp** | `sha256sum` file local, so với SHA256 trong manifest | Khớp 100% (không khớp = file lỗi, tải lại) |
| **Video mở được** | `ffprobe` (video) / mở file (tài liệu) | Đúng định dạng, đúng độ phân giải, đúng thời lượng |

- **File tải lỗi (kích thước sai, SHA256 không khớp, ffprobe lỗi) thì tải lại** (theo cách mục 6.2) — không dùng file lỗi.
- **Kiểm tra trên máy là chẩn đoán duy nhất đáng tin** — báo cáo "đã tải xong" của trình duyệt không đủ.

---

## 7. Nội dung folder slot — checklist đầy đủ

### 7.1. Checklist folder slot (kiểm tra trước khi bàn giao cho Antigravity)
| File | Bắt buộc? | Ghi chú |
|---|---|---|
| `script.md` | ✅ Bắt buộc | Kịch bản thường (cho Flow) |
| `script-tagged.md` | ✅ Bắt buộc | Kịch bản tagged (cho Antigravity) |
| `product.md` | ✅ Bắt buộc | Thông tin sản phẩm + SKU hero |
| `hero-[sku].png` | ✅ Bắt buộc | Ảnh hero đúng SKU (định dạng tùy nguồn: .png/.jpg/.webp) |
| `storyboard-[sku].md` | ✅ Bắt buộc | Bảng scaffold cảnh |
| `flow-canh-C1-v01.mp4` … `flow-canh-C8-v01.mp4` | ✅ Bắt buộc | Đủ số cảnh theo storyboard (thường 8 clip) |
| `manifest-flow.md` | ✅ Bắt buộc | Ghi job ID, credit, thông số clip, SHA256, cờ |
| `canh-tram/` (subfolder) | ✅ Bắt buộc (tạo sẵn) | Subfolder phải có, kể cả khi không có clip trám |
| `canh-tram/tram-[NN].mp4` | ⚠️ Nếu có | Clip trám dùng được (nếu không có thì ghi "0 clip trám dùng được" trong manifest-tram.md) |
| `canh-tram/manifest-tram.md` | ✅ Bắt buộc | Ghi nguồn, cảnh, đoạn dùng được, quyền sử dụng |
| `final.mp4` | ⏳ Sau Antigravity | Upload sau khi Antigravity dựng xong |
| `final_v02.mp4` | ⏳ Nếu có sửa | Bản sửa sau Final-QC (nếu có) |
| `phieu-qc.md` | ⏳ Sau Final-QC | Kết quả Final-QC |
| `final.srt` | ⏳ Sau Final-QC | SRT từ ASR có timestamp (bằng chứng đồng bộ A/V, cổng 5) |
| `bang-dong-bo.md` | ⏳ Sau Final-QC | Bảng đồng bộ giọng-hình (cổng 5) |

- **Script `scripts/check-drive-folder.py`** tự động kiểm tra checklist này cho folder local (xem mục 13).
- **Chỉ bàn giao cho Antigravity khi đủ file bắt buộc** — thiếu file bắt buộc thì chưa DONE (ghi rõ file nào thiếu, lý do).

### 7.2. Quy tắc nội dung folder slot
- **Không lưu file thừa trong folder slot** — không lưu bản clip đã loại (v01 sai hero), không lưu file tạm, không lưu file trùng (2 bản script.md khác nhau).
- **Không lưu file của video khác trong folder slot này** — mỗi video chỉ có tài sản của chính nó.
- **File nào không dùng nữa thì xóa khỏi folder slot** (ví dụ: clip v01 đã loại, bản script cũ) — nhưng **xóa trên Drive phải hỏi trước** (mục 0.3 — file trên Drive là tài sản duy nhất).

---

## 8. Manifest — ghi lại bằng chứng

### 8.1. manifest-flow.md — ghi những gì
| Mục | Nội dung | Ví dụ |
|---|---|---|
| Tài khoản Flow | "Tài khoản Ultra 1" / "Tài khoản Ultra 2" (không ghi email) | Tài khoản Ultra 1 |
| Link project Flow | Link project của video | https://flow.google.com/project/... |
| Credit trước / sau | Số credit trước khi tạo clip đầu tiên, sau khi tạo xong clip cuối cùng | 22.002 → 21.804 (dùng 198) |
| Từng clip | Tên file, thời lượng (giây), độ phân giải, FPS, kích thước (byte), SHA256, số lần tạo (v01/v02/v03) | C1: flow-canh-C1-v01.mp4, 3,00s, 1080x1920, 24fps, 7.871 byte, SHA256 61ae4b80... |
| Cờ | Vấn đề của clip (mô tả rõ, để Antigravity + Final-QC biết) | C3: nhãn cổng thừa — QC soi kỹ. C5: đổi sang ảnh neo phụ do ảnh chính bị chặn. |
| T/R/A dự kiến | T = tổng timeline, R = giây footage thật, A = giây AI | T/R/A = 40/0/40 (chỉ ghi nhận, không fail/block) |
| Ngày / giờ | Ngày sản xuất, giờ bắt đầu / kết thúc tạo clip | 07/12/2026, 23:16–00:05 |

- **Script `scripts/make-manifest.py`** tự động tạo manifest-flow.md từ file thật trên máy (kích thước, SHA256, thời lượng, FPS đọc bằng ffprobe) — xem mục 13.
- **Manifest phải ghi số liệu thật** (đọc từ file, không ghi nhớ bằng miệng, không đoán).

### 8.2. manifest-tram.md — ghi những gì
| Mục | Nội dung |
|---|---|
| Từng clip trám | Tên file (`tram-[NN].mp4`), nguồn (link), cảnh (clip này dùng cho cảnh nào), đoạn dùng được (từ giây nào tới giây nào), quyền sử dụng (dùng được / REFERENCE_ONLY + lý do) |
| Clip thật đã xác minh (tái sử dụng) | Liệt kê clip thật từ video trước (cùng sản phẩm, đúng SKU, đã xác minh quyền) để Antigravity biết có thể dùng lại |
| T/R/A dự kiến | T = tổng timeline, R = giây footage thật dự kiến dùng, A = giây AI (chỉ ghi nhận) |
| Số clip trám dùng được | Số lượng (0 cũng ghi rõ "0 clip trám dùng được" — không để trống) |

### 8.3. Quy tắc viết manifest
- **Manifest ghi số liệu thật, không ghi nhớ bằng miệng.**
- **Manifest lưu cùng folder với file nó mô tả** (manifest-flow.md ở gốc folder slot, manifest-tram.md trong subfolder canh-tram).
- **Manifest cập nhật khi file thay đổi** — clip tạo lại (v01 → v02) thì cập nhật manifest (xóa dòng v01, thêm dòng v02). Manifest cũ không cập nhật là manifest sai.
- **Manifest là bằng chứng** — khi có tranh cãi (file nào đúng, clip nào đã duyệt, credit dùng bao nhiêu) thì đối chiếu manifest, không đối chiếu trí nhớ.

---

## 9. Bàn giao cho Antigravity — Drive là cầu nối duy nhất

### 9.1. Vì sao phải qua Drive (nhắc lại — quan trọng nhất)
- **Antigravity không tự tải clip Flow được** — trình duyệt của nó không đăng nhập tài khoản Google, gặp lỗi 403 khi mở link Flow/Drive.
- **Antigravity không tải được qua URL** — phải upload file thật lên Drive (mục 5).
- **Clip Flow phải nằm trong folder slot trên Drive** thì Antigravity mới lấy được (đường file-grant).

### 9.2. Antigravity import folder Drive như thế nào
1. Mở Antigravity, vào **project** của khách hàng (lấy từ khách hàng lúc setup — xem mục 14).
2. **Import folder Drive** chứa các folder ngày/video (folder gốc — xem mục 1) vào project.
3. Antigravity đọc được cấu trúc folder (folder ngày → folder slot → file) sau khi import.
4. **Mỗi video một conversation riêng** — tạo conversation MỚI cho video này, không dùng chung conversation cho nhiều video (sẽ tràn context, agent quên/lẫn video).

### 9.3. Quy trình bàn giao cho 1 video (Phần 2)
1. **Kiểm tra folder slot đủ file** (checklist mục 7.1) — thiếu file bắt buộc thì chưa bàn giao.
2. Tạo **conversation Antigravity MỚI** cho video này.
3. **Cài Voice Studio TRƯỚC TIÊN** trong conversation mới.
4. **Kiểm tra health Voice Studio:** GET `http://localhost:3900/health` phải trả về `status: "ok"`, và GET `http://localhost:3900/setup/status` phải có `models_ready: true`.
5. **Chỉ khi health OK mới gửi lệnh dựng.** Không dựng khi Voice Studio chưa sẵn sàng.
6. Nếu health FAIL: cài/khởi động lại Voice Studio TRONG conversation đó rồi kiểm tra lại; không mở conversation mới để "fix" khi health fail.
7. **Gửi MỘT LỆNH DUY NHẤT** — toàn bộ source (clip Flow + cảnh trám trong folder slot) + kịch bản **TAGGED** (`script-tagged.md`) + prompt dựng (xem skill Antigravity / prompt v2).
8. Antigravity dựng xong → kiểm tra final → Final-QC → upload final + phiếu QC vào folder slot (mục 5.5).

### 9.4. Quy tắc bàn giao
- **Mỗi video một conversation riêng** — không dùng chung conversation cho nhiều video.
- **Voice Studio cài trước, health OK rồi mới dựng** — không dựng khi Voice Studio chưa sẵn sàng.
- **Gửi đủ source trong 1 lệnh** — không gửi từng phần (Antigravity dễ quên / lẫn source).
- **Kịch bản gửi Antigravity là bản TAGGED** (`script-tagged.md`) — Flow dùng bản thường, Antigravity dùng bản tagged. Không gửi nhầm.
- **Nếu Antigravity báo không thấy file:** kiểm tra file đã upload lên Drive chưa (mục 5.4), kiểm tra đúng folder slot chưa (mục 7.1), kiểm tra Antigravity đã import đúng folder gốc chưa (mục 9.2). Không gửi lại file qua URL (Antigravity không tải được).

---

## 10. Backup giọng (Voice Studio) — folder voice-backup

### 10.1. Vì sao cần backup giọng
- Voice Studio chạy trong **mỗi conversation Antigravity = một máy ảo (VM) mới** — thư mục giọng trên VM mới không chia sẻ với VM cũ.
- Giọng đã clone sẵn **không có sẵn** trên VM mới (chỉ có profile demo) — phải **nạp lại giọng** trong mỗi conversation mới (từ file backup) hoặc dùng giọng đã backup trên Drive.
- **Backup giọng lên Drive** để mọi conversation sau dùng chung — không phải nạp lại từ đầu mỗi lần.

### 10.2. Nội dung folder backup giọng
| File | Nội dung |
|---|---|
| `ref-audio.mp3` | Đoạn giọng mẫu (~10–30 giây, đoạn sạch — không nhạc nền, không tiếng ồn) — dùng để nạp lại giọng |
| `ref-text.txt` | Văn bản của đoạn mẫu (đúng từng chữ trong ref-audio) — dùng để kiểm chứng giọng sau khi nạp |
| `profile-info.md` | Tên profile giọng + ID profile (nếu có) + ngày backup |

### 10.3. Khi nào tạo folder backup giọng
- **SAU khi setup môi trường xong** — folder `voice-backup-[tên giọng]` được tạo sau khi setup môi trường hoàn tất, lúc lần đầu cần backup giọng (khi phát hiện giọng không có trên VM mới và phải nạp lại). **Không tạo folder này trong bước setup môi trường.**
- **Folder `Skill antigravity` thì tạo TRONG bước setup môi trường** (khác với folder backup giọng — không nhầm 2 thời điểm này).
- **Sau khi backup xong:** ghi ID folder backup vào file theo dõi (để các video sau dùng chung — không tạo folder backup mới cho mỗi video).
- **Một giọng chỉ có 1 folder backup** — không tạo nhiều folder backup cho cùng 1 giọng.

### 10.4. Quy tắc backup giọng
- **Đoạn mẫu phải sạch** (~10–30 giây, không nhạc nền, không tiếng ồn, giọng rõ) — đoạn mẫu bẩn thì giọng nạp lại sẽ kém.
- **Ref-text phải đúng từng chữ** trong ref-audio — sai chữ thì kiểm chứng giọng sẽ sai.
- **Kiểm chứng sau khi nạp lại:** cho Voice Studio đọc thử 1 câu tiếng Việt → nghe thử → khớp giọng gốc thì mới dùng để dựng video.
- **Không clone lại giọng mới cho từng video** — dùng giọng đã clone sẵn (từ backup), không clone lại.

---

## 11. Dung lượng Drive — kiểm tra trước khi sản xuất

### 11.1. Kiểm tra dung lượng
- **Kiểm tra dung lượng Drive trước mỗi lượt sản xuất** (đặc biệt là lượt đầu tiên trong ngày).
- Một video cần khoảng **~100–300 MB** trên Drive (8 clip Flow ~10–30 MB/clip + cảnh trám + final ~70 MB).
- 10 video/ngày cần khoảng **~1–3 GB** — kiểm tra đủ dung lượng cho cả lượt trước khi bắt đầu.

### 11.2. Khi Drive gần đầy / đầy
- **Báo lại ngay** (ghi rõ dung lượng còn lại, dung lượng cần cho lượt này).
- **Không xóa file trên Drive khi chưa hỏi** — file trên Drive là tài sản duy nhất của video (bản local có thể mất). Xóa nhầm là mất video.
- **Không xóa file blind** (xóa hàng loạt không kiểm tra) — chỉ xóa file đã xác nhận không cần nữa (clip đã loại, bản script cũ, video đã đăng lâu và đã lưu local).
- **Ưu tiên:** dọn file thừa (clip đã loại, bản cũ) trước; nếu vẫn không đủ thì báo khách hàng nâng cấp dung lượng (không tự mua thêm dung lượng khi chưa hỏi).

---

## 12. Lỗi thường gặp + cách xử lý

| Lỗi | Dấu hiệu | Xử lý |
|---|---|---|
| **Drive từ chối upload** | Báo "không phải file đã cấp cho task" | Cấp file local qua `files` rồi upload lại (mục 5.1) — không upload file trình duyệt tự tải |
| **File tải về không có trên máy / 0 byte** | Trình duyệt báo đã tải nhưng file không có | Mở preview trong tab mới rồi bấm "Tải xuống" (mục 6.2); kiểm tra lại SHA256 |
| **Drive web không tạo được file .md** | Không có nút tạo file .md | Tạo Google Tài liệu đặt tên .md (mục 5.2) hoặc upload file .md từ máy local |
| **Folder trùng tên** | 2 folder cùng tên trong cùng folder cha | Dùng ID folder để phân biệt (mục 4.4); ghi ID vào file theo dõi; không tạo folder trùng nữa |
| **Antigravity không thấy file** | Antigravity báo không tìm thấy clip / kịch bản | Kiểm tra file đã upload lên Drive chưa (mục 5.4), đúng folder slot chưa (mục 7.1), Antigravity đã import đúng folder gốc chưa (mục 9.2) |
| **Drive connector báo 404** | Công cụ Drive báo không tìm thấy folder/file | **Không có nghĩa là file mất** — tài khoản Drive đã kết nối trên máy có thể khác tài khoản Drive của pipeline. Dùng bản local đã xác minh (SHA256) hoặc mở Drive bằng trình duyệt để kiểm tra. Không kết luận file mất chỉ vì connector báo 404. |
| **SHA256 không khớp sau khi tải** | SHA256 file local khác SHA256 trong manifest | File tải lỗi — tải lại (mục 6.2); không dùng file lỗi |
| **Dung lượng Drive đầy** | Không upload được, báo hết dung lượng | Báo lại (mục 11.2); không xóa file khi chưa hỏi |
| **Clip Flow chỉ có trên VM + project Flow** | Clip không có trên Drive (Drive từ chối file trình duyệt tự tải) | Tải clip về máy local (mục 6) → cấp file local qua `files` → upload lên Drive (mục 5.1) |
| **Google Doc tên .md khó tìm** | Không thấy file .md trong folder (do là Google Doc, không hiện icon .md) | Tìm bằng tên file (search trên Drive) hoặc ghi ID Google Doc vào file theo dõi (mục 5.2) |

---

## 13. Script kèm theo

### 13.1. `scripts/check-drive-folder.py` — Kiểm tra folder slot local trước khi upload
- **Dùng để:** kiểm tra folder slot trên máy local (staging) có đủ file và đúng quy ước đặt tên không, trước khi upload lên Drive.
- **Kiểm tra:** đủ file bắt buộc (script.md, script-tagged.md, product.md, hero, storyboard, clip Flow, manifest-flow.md, canh-tram/manifest-tram.md); tên folder slot đúng định dạng (`video [giờ]`); tên file đúng quy ước (mục 3); không có file thừa (clip đã loại v01 khi đã có v02, file tạm, file trùng); subfolder canh-tram có đúng không.
- **Cách dùng:** `python3 check-drive-folder.py /duong/dan/folder-slot/ --slot 0h30` (kiểm tra folder slot `video 0h30`).
- **Kết quả:** PASS / FAIL + liệt kê từng lỗi (file nào thiếu, tên nào sai, file thừa nào). FAIL thì sửa trên máy local trước khi upload — không upload folder lỗi lên Drive.

### 13.2. `scripts/make-manifest.py` — Tạo manifest từ file thật trên máy
- **Dùng để:** tạo `manifest-flow.md` và `manifest-tram.md` từ file thật trên máy local (kích thước, SHA256, thời lượng, FPS đọc bằng ffprobe) — manifest ghi số liệu thật, không ghi tay.
- **Cách dùng:**
  - Tạo manifest-flow.md: `python3 make-manifest.py /duong/dan/folder-slot/ --type flow`
  - Tạo manifest-tram.md: `python3 make-manifest.py /duong/dan/folder-slot/canh-tram/ --type tram`
  - Lưu manifest vào file: thêm `--out <file.md>` (ví dụ: `python3 make-manifest.py /duong/dan/folder-slot/ --type flow --out manifest-flow.md`)
- **Kết quả:** mặc định script **chỉ in manifest ra màn hình, không lưu file**. Chỉ khi truyền `--out <file.md>` thì script mới lưu manifest vào file đó (ghi đè file cũ nếu có — kiểm tra lại trước khi ghi đè).
- **Chỉ liệt kê bản clip đã duyệt mới nhất:** với mỗi cảnh, script chỉ liệt kê bản clip mới nhất (v02 thay v01) — bản cũ đã loại không có trong manifest (mục 3.2: chỉ giữ bản đã duyệt).
- **Yêu cầu:** máy đã cài `ffprobe` (thuộc bộ ffmpeg) và `sha256sum` (có sẵn trên Linux/Mac).
- **Lưu ý:** script chỉ ghi số liệu kỹ thuật (tên file, kích thước, SHA256, thời lượng, FPS) — các mục khác (job ID, credit, cờ, nguồn trám, quyền sử dụng) phải điền thêm bằng tay sau khi script chạy (script để chỗ trống cho các mục này).

### 13.3. Quy tắc dùng script
- Script là **công cụ hỗ trợ kiểm tra và tạo manifest**, không thay thế kiểm tra bằng mắt trên Drive (mục 5.4 — mở folder, đếm file, xem kích thước).
- Chạy `check-drive-folder.py` cho **mọi folder slot** trước khi upload — không upload folder chưa kiểm tra.
- Chạy `make-manifest.py` để tạo manifest từ file thật — không ghi manifest bằng tay (dễ sai số liệu).
- Nếu script báo PASS nhưng kiểm tra trên Drive phát hiện lỗi (ví dụ: file thiếu trên Drive, tên sai) thì **kiểm tra trên Drive thắng** — sửa trên Drive.

---

## 14. Cần lấy từ khách hàng lúc setup (không có sẵn trong skill)

Skill này không chứa thông tin tài khoản. Khi setup cho khách hàng mới, lấy các thông tin sau từ khách hàng (chỉ lấy, không ghi sẵn giá trị thật vào skill):

| Thông tin cần lấy | Dùng để làm gì |
|---|---|
| Folder gốc trên Drive (tên folder + ID) | Để tạo folder ngày/slot bên trong (xem mục 1–2) |
| Project Antigravity (tên project) | Để import folder Drive và tạo conversation dựng video (xem mục 9) |
| Giọng đọc Voice Studio đã clone sẵn (tên giọng) | Để backup giọng và nạp lại giọng trong Antigravity (xem mục 10) |
| Tài khoản TikTok + Showcase | Để biết sản phẩm nào đã có trong Showcase (video làm cho sản phẩm chưa có trong Showcase thì không đăng được) |
| Quy tắc riêng của khách hàng (nếu có) | Ví dụ: tên folder khác quy ước, số slot khác 10, folder backup khác — ghi đè lên quy tắc mặc định trong skill và ghi rõ đã ghi đè |

**Bảo mật:** không ghi mật khẩu, mã xác minh, hay thông tin đăng nhập vào skill hay bất kỳ file nào của bộ skill. Thông tin đăng nhập chỉ dùng lúc setup qua kênh bảo mật riêng, không lưu trong skill.

---
name: tiktok-lam-video-flow
description: Làm video bằng Google Flow — tạo 100% clip kịch bản theo voice (8 cảnh, 9:16, không thoại, không lip-sync) + tìm cảnh trám, kiểm tra clip, bàn giao Drive cho Antigravity. Dùng khi đã có kịch bản (script.md) cho một video đã chốt sản phẩm, trước bước Antigravity dựng video. Đầu ra: clip Flow flow-canh-C1..C8-v01.mp4 + manifest-flow.md + cảnh trám trong canh-tram/ + manifest-tram.md.
---

# LÀM VIDEO BẰNG FLOW — TikTok Shop Affiliate

> **Skill này là Bước 3 trong Quy trình sản xuất (làm video).**
> Chỉ làm theo workflow mới nhất. Workflow cũ (tạo video bằng AI khác, prompt cũ, không có cảnh trám, không có Product Lock) đã bị thay thế hoàn toàn — không dùng nữa.
> **Vì sao dùng Flow:** công cụ tạo video AI dùng trước đó (Muse AI) bị chặn HTTP 403 `video_not_available` — đã xác minh nhiều lần, tình trạng kéo dài — nên từ 04/12 chuyển hẳn sang Google Flow làm 100% clip kịch bản, không dùng Muse AI làm video nữa.
> Skill này KHÔNG chứa bất kỳ thông tin tài khoản nào của khách hàng (không tên tài khoản TikTok, không email Google, không mật khẩu, không voice clone, không nhân vật, không Drive). Các giá trị thuộc về tài khoản được liệt kê ở mục 16 — lấy từ khách hàng lúc setup, không có sẵn trong skill.

---

## 0. Mục đích và vị trí trong workflow

### 0.1. Bước này làm gì
Tạo **100% clip kịch bản** bằng Google Flow (video AI) theo kịch bản voice đã viết, đồng thời tìm thêm **cảnh trám (filler)** trên mạng để Antigravity có đủ nguồn dựng video. Flow tạo hình ảnh chuyển động; **Flow không tạo giọng đọc** (giọng đọc do Voice Studio làm ở bước Antigravity).

### 0.2. Khi nào chạy bước này
- Sau khi **Bước 2 (Viết kịch bản)** đã có `script.md` (bản thường) cho slot đó.
- Mỗi video làm **một Flow project riêng** — không dùng chung project cho nhiều video.
- Chạy trong **Phần 1** của pipeline (cùng với pre-flight + Gemini + tìm trám). Phần 2 (upload clip + Antigravity) chạy sau khi clip đã kiểm tra xong.

### 0.3. Đầu vào của bước này (phải có đủ mới làm)
| Đầu vào | Lấy ở đâu | Ghi chú |
|---|---|---|
| `script.md` (bản thường) | Bước 2 | **Flow dùng bản THƯỜNG, không dùng bản tagged** — bản tagged có lệnh cảm xúc, Flow không cần |
| Ảnh hero sản phẩm (đúng SKU hero) | File ảnh hero của slot | Làm ảnh đầu vào (Ingredients) cho Flow |
| Ảnh PDP / thông tin sản phẩm | File PDP của slot | Để viết Product Lock + kiểm tra clip đúng sản phẩm |
| Ảnh nhân vật cố định của kênh | Folder nhân vật của khách hàng (lấy lúc setup) | Làm ảnh đầu vào cho cảnh có nhân vật — xem mục 8 |
| Góc video + Product Lock + Context Lock | File flow-plan của slot | Product Lock + Context Lock dùng NGUYÊN VĂN trong mọi prompt |
| Tài khoản Google có gói Ultra đã đăng nhập Flow | Trình duyệt đã có session (xem mục 2) | **Không đăng nhập mới** — xem mục 2.3 |

### 0.4. Đầu ra của bước này (bàn giao cho bước Antigravity)
| Đầu ra | Vị trí | Ghi chú |
|---|---|---|
| Clip Flow `flow-canh-C1-v01.mp4` … `flow-canh-C8-v01.mp4` | Gốc folder slot | 8 clip (số cảnh điều chỉnh theo voice thực tế — xem mục 5) |
| `manifest-flow.md` | Gốc folder slot | Ghi job ID, credit trước/sau, thông số từng clip, SHA256, cờ |
| Cảnh trám `tram-[NN].mp4` | Subfolder `canh-tram` của folder slot | Clip filler tìm được trên mạng (nếu có) |
| `manifest-tram.md` | Subfolder `canh-tram` | Nguồn, cảnh, đoạn dùng được, quyền sử dụng của từng clip trám |
| `storyboard-[sku].md` | Gốc folder slot | **BẢNG** scaffold cảnh (không phải ảnh composite nhiều ô) |

### 0.5. Quy tắc làm việc của bước này
- **Flow tạo 100% clip kịch bản.** Không dùng công cụ tạo video AI khác cho clip kịch bản.
- **Clip Flow: không thoại, không lip-sync, chỉ âm thanh sản phẩm/hành động/môi trường.** (Xem mục 6 — prompt luôn ghi rõ "No human speech...".)
- **Tối đa 2 job đồng thời** (2 video cùng lúc, hoặc 2 cảnh cùng lúc trong 1 video).
- **Không tạo lại clip đã đạt.** Clip nào đã duyệt thì giữ nguyên, không tạo lại.
- **Không dừng toàn bộ lượt sản xuất** vì 1 cảnh Flow lỗi — xử lý theo mục 14 (retry → đổi cách tiếp cận → dùng ảnh PDP với chuyển động nhẹ / footage thật → BLOCKED nếu không được).
- **Ghi lại mọi thứ vào manifest-flow.md** (job ID, credit trước/sau, thông số clip, SHA256, cờ) — không ghi nhớ bằng miệng.

---

## 1. Flow là gì — và Flow KHÔNG làm gì

### 1.1. Flow làm gì
- Google Flow (flow.google.com) là công cụ tạo video AI: đưa ảnh đầu vào (Ingredients) + prompt mô tả cảnh → Flow tạo clip video ngắn (vài giây) theo mô tả.
- Model dùng: **"Omni 1.2 Flash"** (tên đầy đủ có thể hiển thị khác — thấy tên đó thì chọn, không dừng hỏi).
- Flow tạo clip theo **từng cảnh** (mỗi cảnh = 1 lần tạo). Một video ~40s cần khoảng **8 cảnh** (xem mục 5).
- **Lý do chọn Flow:** công cụ tạo video AI dùng trước đó (Muse AI) bị chặn HTTP 403 `video_not_available` — đã xác minh nhiều lần, tình trạng kéo dài — nên Flow là công cụ duy nhất làm clip kịch bản, không quay lại Muse AI.

### 1.2. Flow KHÔNG làm gì
| Flow KHÔNG làm | Ai làm thay |
|---|---|
| Không tạo giọng đọc / thoại / lip-sync | Voice Studio làm giọng đọc ở bước Antigravity |
| Không tự chia cảnh từ kịch bản theo ý mình | Người làm Flow chia cảnh theo voice (mục 5) — Flow chỉ tạo đúng cảnh được yêu cầu |
| Không hiển thị FPS của clip | Phải kiểm tra FPS bằng ffprobe sau khi tải về (clip tải về thường là 24fps — xem mục 11) |
| Không tự tải clip lên Drive | Người làm Flow tải clip về máy rồi upload lên Drive qua đường file-grant (mục 13) |
| Không tự lấy clip (Antigravity không tự tải được clip Flow) | Clip Flow phải đi qua folder slot trên Drive để Antigravity lấy (mục 13) |

---

## 2. Tài khoản, đăng nhập, credit

### 2.1. Tài khoản Flow — chỉ dùng tài khoản Google có gói Ultra
- Flow chỉ dùng **tài khoản Google có gói Ultra** (lấy từ khách hàng lúc setup — xem mục 16).
- **Không dùng tài khoản Google gói thường (Pro) cũ** hoặc bất kỳ tài khoản nào liên quan tới tài khoản cũ — Flow trên tài khoản cũ không đủ credit / không ổn định.
- Nếu có **2 tài khoản Ultra**, luân phiên đều credit giữa 2 tài khoản (video này tài khoản A, video sau tài khoản B) — không dồn hết vào 1 tài khoản.
- **Ghi rõ tài khoản nào đang dùng** trong manifest-flow.md của từng video (ghi dạng "Tài khoản Ultra 1" / "Tài khoản Ultra 2" — không ghi email vào manifest).

### 2.2. Credit — kiểm tra trước mỗi lượt chạy
- **Kiểm tra credit live trước mỗi lượt chạy.** Không đoán credit còn bao nhiêu.
- Mức tiêu hao thực tế (tham chiếu): **~15–30 credit/clip**, tức **~120–260 credit/video 8 clip** (tùy độ dài clip và số lần tạo lại). Một video có thể tốn thêm ~15 credit cho mỗi lần tạo lại 1 cảnh.
- 10 video/ngày cần khoảng **~1.500–3.000 credit** — kiểm tra đủ credit cho cả lượt trước khi bắt đầu (nếu không đủ thì báo lại, không chạy dở rồi hết credit giữa chừng).
- **Ghi credit trước/sau vào manifest-flow.md** cho từng video (số credit trước khi tạo clip đầu tiên, số credit sau khi tạo xong clip cuối cùng).
- Credit có ngày reset theo chu kỳ gói — ghi ngày reset vào manifest nếu thấy (để biết khi nào credit hồi lại).

### 2.3. Đăng nhập — CẤM đăng nhập mới
- **Chỉ dùng trình duyệt đã có session Flow sẵn.** Không đăng nhập mới vào Flow trên trình duyệt chưa có session.
- **Không tự đăng nhập mới bằng mật khẩu** — nếu phiên Flow hết hạn / tài khoản bị đăng xuất thì **báo lại** (không tự xử lý đăng nhập).
- **Chuyển tài khoản: chỉ dùng switch-account, không sign-out.** Sign-out rồi đăng nhập lại có thể kích hoạt xác minh điện thoại — cấm.
- **Xác minh Google (nếu gặp): chỉ dùng Authenticator TOTP** — "Try another way" → Google Authenticator → lấy mã 6 số từ công cụ TOTP của khách hàng. **Không bao giờ** dùng xác minh bằng chạm "Yes" trên điện thoại, mã email, hoặc mã SMS.
- **Không thử đăng nhập mới trên trình duyệt không có session** — đăng nhập mới tự động kích hoạt xác minh điện thoại của khách hàng.

### 2.4. Nếu tài khoản Flow bị đăng xuất
- **Dừng bước Flow cho video đó, báo lại ngay** (ghi rõ tài khoản nào, lúc nào, đang làm video nào).
- **Không tự đăng nhập lại.** Không dùng tài khoản khác thay thế mà không hỏi (đổi tài khoản đổi credit, đổi lịch sử project).
- Trong lúc chờ: có thể làm các việc không cần Flow (tìm cảnh trám, chuẩn bị storyboard, viết manifest) — không ngồi chờ.

---

## 3. Cấu hình Flow — cài đặt cho mọi video

| Cài đặt | Giá trị | Ghi chú |
|---|---|---|
| **Chế độ** | **Ingredients** (đưa ảnh vào) | Luôn dùng Ingredients — Flow cần ảnh hero + ảnh nhân vật làm đầu vào |
| **Tỷ lệ khung hình** | **9:16** (dọc) | Video TikTok dọc — không dùng 16:16, không dùng 16:9 |
| **Số lượng** | **x1** (1 clip/lần tạo) | Không tạo nhiều biến thể cùng lúc (tốn credit, khó kiểm tra) |
| **Độ dài clip** | **10s nếu có (ưu tiên)** | Flow cho chọn độ dài — ưu tiên 10s, rồi cắt ngắn theo scaffold (xem mục 5) |
| **Model** | **Omni 1.2 Flash** (nếu thực tế có) | Thấy tên model đó thì chọn, không dừng hỏi |
| **Độ phân giải** | **1080p** | Clip AI 1080p nếu công cụ cho — ghi độ phân giải thực tế vào manifest |

### 3.1. Lưu ý về cấu hình
- **Không đổi cấu hình giữa chừng trong 1 video** — tất cả 8 clip cùng 1 cấu hình (9:16, 1080p, Omni 1.2 Flash).
- Nếu Flow không có tùy chọn 10s (chỉ có 5s hoặc 8s) thì dùng tùy chọn dài nhất có, rồi điều chỉnh scaffold (mục 5) cho khớp.
- **FPS: Flow không hiển thị FPS** — clip tải về thường là 24fps. Ghi FPS thực tế (đọc bằng ffprobe) vào manifest-flow.md, không đoán.

---

## 4. Chuẩn bị trước khi tạo clip

### 4.1. Đọc kịch bản thường (`script.md`) — Flow dùng bản này
- Mở `script.md` (bản thường — **không dùng bản tagged**, bản tagged có lệnh cảm xúc `[pause]`, `[emphasis]`... mà Flow không cần).
- Đọc kỹ từng câu voice — mỗi câu (hoặc mỗi ý) sẽ thành **1 cảnh** (xem mục 5).
- Ghi lại: tổng thời lượng voice (~40s), nhịp AIDA (hook ở đâu, nỗi đau ở đâu, sản phẩm ở đâu, CTA ở đâu).

### 4.2. Chuẩn bị ảnh đầu vào (Ingredients)
| Ảnh | Dùng cho | Ghi chú |
|---|---|---|
| **Ảnh hero sản phẩm** (đúng SKU hero) | Mọi cảnh (làm ảnh tham chiếu sản phẩm) | Ảnh rõ, đúng mẫu/màu/biến thể hero — sai SKU hero thì clip sai sản phẩm |
| **Ảnh PDP** (trang sản phẩm) | Cảnh cần tham chiếu chi tiết sản phẩm | Dùng làm ảnh đầu vào khi cần Flow giữ đúng hình dáng sản phẩm |
| **Ảnh neo nhân vật** (ảnh chính + ảnh phụ) | Cảnh có nhân vật | Xem mục 8 — chỉ tải ảnh cần dùng, không tải cả bộ mỗi lần |

- **Không tải cả bộ ảnh nhân vật mỗi lần** — chỉ tải ảnh cần cho video này (ảnh neo chính + ảnh phụ cho cảnh cụ thể), tái sử dụng ảnh đã tải khi có thể.
- Ảnh đầu vào phải **rõ, đúng SKU, đúng nhân vật** — ảnh mờ / sai SKU / sai nhân vật thì clip ra sai theo.

### 4.2.1. Quy tắc ảnh tham chiếu sản phẩm (BẮT BUỘC — quy tắc mới 08/12/2026)
- **Lý do:** nhiều video làm ra sản phẩm trên video không giống sản phẩm trên hình ảnh listing. Quy tắc này sửa đúng lỗi đó.
- **Trước khi chạy Flow, TẢI HÌNH ẢNH THẬT của sản phẩm về** (nhiều góc độ nếu có — ảnh PDP/listing, ảnh chi tiết, ảnh góc khác nhau) và **NÉM các ảnh đó vào Flow cùng với ảnh nhân vật**, để sản phẩm tạo ra trong video giống đúng sản phẩm thật — giống hệt cách ném ảnh nhân vật vào để giữ nhân vật cố định.
- **Tối thiểu phải có ÍT NHẤT 1 hình ảnh sản phẩm** cho mỗi video. Ảnh hero sản phẩm + ảnh PDP trong bảng ở mục 4.2 chính là các ảnh này — không được bỏ qua, không được chạy Flow chỉ với ảnh nhân vật mà không có ảnh sản phẩm.
- **Nếu một sản phẩm không có ảnh nào dùng được thì KHÔNG LÀM video đó** — báo lại slot trống / CHỜ ẢNH, không tự bịa sản phẩm bằng Flow (Flow không có ảnh tham chiếu sẽ tự bịa hình dáng sản phẩm, sai với listing).
- Áp dụng cho mọi video từ ca sản xuất 23h ngày 08/12 (cho ngày 09/12) trở đi. Video đã làm xong trước đó thì để nguyên, không làm lại trừ khi user yêu cầu.

### 4.3. Viết Product Lock + Context Lock (trước khi tạo clip đầu tiên)
- **Product Lock** (mô tả sản phẩm — xem mục 7.1): 1 câu tiếng Anh, mô tả chính xác sản phẩm hero (hình dáng, màu, chi tiết quan trọng, "no readable brand text").
- **Context Lock** (mô tả bối cảnh — xem mục 7.2): 1 câu tiếng Anh, mô tả bối cảnh xuyên suốt video (không gian, ánh sáng, phong cách).
- **Product Lock + Context Lock dùng NGUYÊN VĂN trong mọi prompt** của video đó — không sửa từng cảnh (sửa là mất nhất quán: sản phẩm đổi hình, bối cảnh đổi chỗ).
- Ghi Product Lock + Context Lock vào file flow-plan của slot (để người khác kiểm tra lại được).

### 4.4. Tạo Flow project mới cho video
- Tạo **project Flow MỚI** cho video này (một project / một video — không dùng chung project cho nhiều video).
- Ghi **link project Flow** vào manifest-flow.md (để tìm lại project khi cần tạo lại clip).
- Kiểm tra: project đã đúng tài khoản Ultra chưa (xem mục 2.1), đã đúng cấu hình chưa (xem mục 3).

---

## 5. Chia cảnh (scaffold) — từ voice thành 8 cảnh

### 5.1. Nguyên tắc chia cảnh
- **Kịch bản Gemini chỉ có voice, không chia cảnh sẵn** — người làm Flow **tự suy ra chia cảnh từ voice** (tách theo nhịp AIDA / theo câu thoại).
- Bảng scaffold dưới đây là **mẫu** — điều chỉnh thời lượng/số cảnh theo voice Gemini thực tế, giữ nhịp AIDA và tổng ~40s (30–45s).
- **Số cảnh không bắt buộc là 8** — 8 cảnh là mẫu cho video ~40s. Voice ngắn hơn thì ít cảnh hơn, voice dài hơn thì nhiều cảnh hơn. Điều chỉnh theo voice thực tế, không ép đúng 8 cảnh.
- **Một câu = một cảnh** (hoặc một ý = một cảnh). Không viết 1 cảnh quay 3 việc khác nhau (Flow không biết quay cái nào trước).
- **Thứ tự cảnh = thứ tự câu trong voice.** Câu nào nói trước thì cảnh đó xuất hiện trước.

### 5.2. Bảng scaffold mẫu (8 cảnh, ~40s)

| Cảnh | Nhịp AIDA | Thời lượng | Hành động (ví dụ — thay bằng voice thực tế) |
|---|---|---|---|
| **C1** | Hook | 0–3s | Bối cảnh + sản phẩm xuất hiện — tình huống bất ngờ / giật gân |
| **C2** | Vấn đề | 3–8s | Nhân vật gặp nỗi đau (nhìn sản phẩm / nhìn vấn đề) |
| **C3** | Nỗi đau / Demo 1 | 8–14s | Demo tính năng 1 (hành động cụ thể, sản phẩm rõ) |
| **C4** | Demo 2 | 14–20s | Demo tính năng 2 (hành động cụ thể, sản phẩm rõ) |
| **C5** | Kết quả | 20–25s | Kết quả sau khi dùng sản phẩm — nhân vật hài lòng |
| **C6** | Sản phẩm | 25–30s | Cận cảnh sản phẩm (chi tiết, hình dáng, bao bì) |
| **C7** | Giá / B-roll | 30–35s | B-roll (nhân vật dùng sản phẩm trong bối cảnh), **KHÔNG sinh chữ giá** |
| **C8** | CTA | 35–40s | B-roll sản phẩm trên bàn/kệ, chừa chỗ cho chữ CTA |

### 5.3. Quy tắc chia cảnh
- **C1 (Hook) ngắn nhất** (3s) — hook phải nhanh, gọn, giữ chân ngay.
- **C3–C4 (Demo) dài nhất** (6s mỗi cảnh) — demo cần thời gian để thấy rõ hành động.
- **C7 (B-roll) không sinh chữ giá** — Flow không được tạo chữ giá trên màn hình (giá chỉ xuất hiện ở caption, không ở clip).
- **C8 (CTA) chừa chỗ cho chữ** — cảnh cuối nên là B-roll sản phẩm, không có chữ, để Antigravity thêm chữ CTA.
- **Ít nhất một cảnh rõ mặt nhân vật** trong mỗi video (xem mục 8.3) — video không có mặt nhân vật nào thì thiếu kết nối.
- **Cảnh có nhân vật: tối đa 1–2 cảnh có mặt** (ưu tiên 1 ảnh neo) — không phải cảnh nào cũng cần mặt. Cảnh chỉ có sản phẩm không cần mặt.

### 5.4. Lưu scaffold thành storyboard
- Lưu bảng scaffold thành file **`storyboard-[sku].md`** ở gốc folder slot.
- Storyboard là **BẢNG** (như mục 5.2) — **không phải ảnh composite nhiều ô** (không ghép nhiều ảnh thành 1 ảnh storyboard).
- Ghi rõ trong storyboard: cảnh nào có nhân vật (kèm ảnh neo nào), cảnh nào chỉ có sản phẩm, thời lượng từng cảnh, hành động từng cảnh.
- Nếu voice thực tế khác scaffold mẫu thì **cập nhật storyboard theo voice thực tế** (không giữ scaffold mẫu sai với voice).

---

## 6. Prompt Flow — mẫu cho từng cảnh

### 6.1. Khuôn prompt chung
Mọi prompt Flow đều có cấu trúc:
1. **Mô tả kỹ thuật:** "One continuous vertical 9:16 smartphone UGC shot, N seconds."
2. **Sản phẩm:** "Exact product from attached PDP reference: [Product Lock]."
3. **Bối cảnh:** "Setting: [Context Lock]."
4. **Camera:** "Camera: static medium shot." (hoặc góc máy phù hợp với cảnh)
5. **Hành động:** "Action: [mô tả hành động bằng tiếng Việt — lấy từ voice]."
6. **Kết thúc:** "End: hold briefly." (hoặc "End: hold on her." cho cảnh có nhân vật)
7. **Chất lượng:** "Real-time movement, natural contact shadows, stable product geometry."
8. **Âm thanh:** "Natural sound only: [âm thanh phù hợp]. No human speech, dialogue, narration, whispering, singing, background voices or music."
9. **Cấm:** "No faces, no captions." (cho cảnh không có người) hoặc quy tắc nhân vật (cho cảnh có người — xem mục 6.3).

### 6.2. Mẫu C1 — Cảnh không có người (Hook)

```
One continuous vertical 9:16 smartphone UGC shot, 3 seconds. Exact product from attached PDP reference: [Product Lock]. Setting: [Context Lock]. Camera: static medium shot. Action: [Hành động hook bằng tiếng Việt — lấy từ voice, ví dụ: "Bàn trang điểm đêm khuya, thỏi son đặt cạnh gương — môi khô xỉn trong gương."]. End: hold briefly. Real-time movement, natural contact shadows, stable product geometry. No faces, no captions. Natural sound only: soft product sounds and quiet room ambience. No human speech, dialogue, narration, whispering, singing, background voices or music.
```

### 6.3. Mẫu C2 — Cảnh có nhân vật (Vấn đề)

```
Use the same adult female character shown in the attached character references (ảnh neo chính). Preserve her facial structure, eye shape, nose, lips, hairline, dark long hair and natural proportions throughout. No identity drift, face swapping, beauty-filter changes or additional people. One continuous vertical 9:16 smartphone UGC shot, 5 seconds. Exact product from attached PDP reference: [Product Lock]. Setting: [Context Lock]. Camera: medium shot, static. Action: [Hành động bằng tiếng Việt — lấy từ voice, ví dụ: "Nhân vật nhìn môi mình trong gương — môi khô, thiếu sức sống trước giờ đi chơi."]. She silently looks naturally; relaxed lips, no speaking or lip-sync. End: hold on her. Natural skin texture, subtle pores, ordinary daylight, realistic blinking and eye focus, relaxed posture, subtle expressions. No beauty filter, waxy skin or exaggerated acting. Natural sound only: soft room ambience. No human speech, dialogue, voice-over, whispering, singing, background voices or music.
```

### 6.4. Các cảnh C3–C8
- **Cùng khuôn C1** (không mặt người) — trừ khi voice yêu cầu có nhân vật thì dùng khuôn C2.
- Thay **hành động** theo bảng scaffold (mục 5.2) + voice Gemini thực tế.
- Thay **thời lượng** theo scaffold (C3–C4: 6s; C5–C8: 5s; điều chỉnh theo voice thực tế).
- **Cảnh có nhân vật:** kèm ảnh neo nhân vật + ảnh sản phẩm PDP làm ảnh đầu vào.
- Video dọc 9:16, ~5–8 giây/clip.

### 6.5. Quy tắc viết prompt
- **Hành động viết bằng tiếng Việt** (lấy từ voice) — Flow hiểu hành động tiếng Việt tốt hơn khi mô tả đúng ngữ cảnh Việt Nam.
- **Phần kỹ thuật viết bằng tiếng Anh** (mô tả kỹ thuật, camera, âm thanh, cấm) — giữ nguyên khuôn tiếng Anh, chỉ thay phần trong [ngoặc vuông].
- **Luôn ghi "No human speech..."** — Flow không được tạo thoại/lip-sync (giọng đọc do Voice Studio làm sau).
- **Luôn ghi "No faces, no captions."** cho cảnh không có người — Flow không được tự thêm mặt người hoặc chữ vào clip.
- **Không nhắc giá trong prompt** — Flow không được sinh chữ giá (C7 ghi rõ "KHÔNG sinh chữ giá").
- **Không yêu cầu Flow tạo chữ** (caption, nhãn, giá) — chữ trên màn hình do Antigravity thêm sau (theo preset text).
- **Product Lock + Context Lock dùng NGUYÊN VĂN** — không sửa từng cảnh (xem mục 7).

---

## 7. Product Lock + Context Lock — dùng nguyên văn trong mọi prompt

### 7.1. Product Lock (mô tả sản phẩm)
- **1 câu tiếng Anh**, mô tả chính xác sản phẩm hero: hình dáng, màu, chi tiết quan trọng, kết thúc bằng **"no readable brand text"** (không chữ thương hiệu đọc được — tránh Flow tự bịa chữ thương hiệu sai).
- **Dùng NGUYÊN VĂN trong mọi prompt** của video đó — không sửa từng cảnh.
- **Viết từ PDP + ảnh hero**, không bịa chi tiết không có trong PDP.
- **Ví dụ Product Lock (sản phẩm thật — dùng làm mẫu, thay bằng sản phẩm của video):**
  - Son tint: `glossy watery lip tint tube with applicator wand, pink-red tint, shiny finish, no readable brand text`
  - Sạc nhanh: `white compact cube GaN fast charger, 3 ports (2 USB-C + 1 USB-A), minimal markings, no other readable text`
  - Máy xông: `white cylindrical ultrasonic essential oil diffuser, minimalist design, soft 7-color LED glow, no readable brand text`
  - Hộp vải: `navy blue polka-dot fabric storage box with steel frame, transparent front window, zipper, 66L, no readable brand text`
- **Product Lock sai thì clip sai sản phẩm** — kiểm tra Product Lock trước khi tạo clip đầu tiên (đối chiếu với ảnh hero + PDP).

### 7.2. Context Lock (mô tả bối cảnh)
- **1 câu tiếng Anh**, mô tả bối cảnh xuyên suốt video: không gian, ánh sáng, phong cách (ví dụ: "Vietnamese young woman's bedroom dressing table at night, warm lamp light, mirror, realistic everyday setting").
- **Dùng NGUYÊN VĂN trong mọi prompt** — không sửa từng cảnh (sửa là bối cảnh đổi chỗ, mất nhất quán).
- **Bối cảnh phải khớp góc video** (góc "phòng tắm" thì bối cảnh là phòng tắm; góc "bàn làm việc" thì bối cảnh là bàn làm việc).
- **Bối cảnh phải thực tế, đời thường** ("realistic everyday setting") — không bối cảnh sang trọng / studio / không gian ảo (không khớp phong cách UGC).

---

## 8. Character Lock — nhân vật cố định xuyên suốt video

### 8.1. Nguyên tắc nhân vật
- **Một nhân vật cố định cho mọi video của kênh** — nhân vật không đổi theo video, không đổi theo sản phẩm.
- Ảnh nhân vật lấy từ khách hàng lúc setup (xem mục 16) — ảnh là khung hình cắt từ video của khách hàng, chỉ dùng khi có quyền.
- **Không dùng nhân vật của kênh khác** — mỗi kênh có nhân vật riêng, không copy nhân vật kênh này sang kênh khác.

### 8.2. Ảnh neo (anchor) — dùng ảnh nào cho cảnh nào
| Loại ảnh | Dùng cho | Ghi chú |
|---|---|---|
| **Ảnh neo chính** (2 ảnh — ảnh 01 và ảnh 06) | Mọi cảnh có nhân vật (mặc định) | Dùng xuyên suốt video — 2 ảnh này là neo chính |
| **Ảnh nhìn xuống** (2 ảnh — ảnh 04 và ảnh 05) | Cảnh nhân vật nhìn xuống (nhìn sản phẩm, nhìn tay, nhìn xuống bàn) | Chỉ dùng khi cảnh yêu cầu nhìn xuống |
| **Ảnh nghiêng nhẹ** (2 ảnh — ảnh 08 và ảnh 09) | Cảnh nhân vật nghiêng nhẹ (góc nghiêng, nhìn sang bên) | Chỉ dùng khi cảnh yêu cầu góc nghiêng |
| Các ảnh còn lại (ảnh 02, 03, 07, 10) | Dự phòng | Dùng khi ảnh neo chính bị chặn hoặc không phù hợp với cảnh |

- **Chỉ cảnh có người mới cần ảnh nhân vật** (1–2 ảnh/cảnh có người, ưu tiên 1 ảnh neo). Cảnh chỉ có sản phẩm không cần mặt.
- **Không tải cả bộ ảnh mỗi lần** — chỉ tải ảnh cần cho video này, tái sử dụng ảnh đã tải khi có thể.
- **Không có ảnh góc 90° (profile), ảnh sau lưng, ảnh toàn thân đã xác minh** — không yêu cầu Flow tạo các góc này (Flow sẽ tự bịa, sai nhân vật).

### 8.3. Quy tắc khi tạo cảnh có nhân vật
- **Kèm ảnh neo + ảnh sản phẩm PDP** làm ảnh đầu vào (Ingredients) cho cảnh có nhân vật.
- **Prompt phải có đoạn giữ nhân vật** (xem mẫu C2 ở mục 6.3): "Preserve her facial structure, eye shape, nose, lips, hairline, dark long hair and natural proportions throughout. No identity drift, face swapping, beauty-filter changes or additional people."
- **Nhân vật không nói, không lip-sync** — "She silently looks naturally; relaxed lips, no speaking or lip-sync."
- **Không bộ lọc làm đẹp, không da sáp, không diễn quá đà** — "No beauty filter, waxy skin or exaggerated acting. Natural skin texture, subtle pores, realistic blinking and eye focus, relaxed posture, subtle expressions."
- **Không thêm người khác** — "No additional people." (Flow hay tự thêm người vào cảnh — phải cấm rõ.)
- **Ít nhất một cảnh rõ mặt nhân vật** trong mỗi video — video không có mặt nhân vật nào thì thiếu kết nối với người xem.
- **Kiểm tra mặt/sản phẩm/chuyển động trước khi duyệt từng clip** (xem mục 10).

### 8.4. Khi Flow chặn ảnh nhân vật (lỗi chính sách)
- **Hiện tượng:** Flow từ chối tạo clip với ảnh neo chính, báo lỗi liên quan tới chính sách người nổi tiếng / nhận diện khuôn mặt.
- **Xử lý:** thử lại **1 lần** với cùng ảnh (đôi khi Flow chặn nhầm, thử lại thì được).
- Nếu vẫn bị chặn: **đổi sang ảnh neo phụ** (ảnh 06 nếu ảnh 01 bị chặn, hoặc ngược lại) hoặc ảnh dự phòng (ảnh 02, 03, 07, 10).
- **Không cố tạo lại nhiều lần với cùng ảnh bị chặn** — tốn credit, không giải quyết được.
- **Ghi vào manifest-flow.md** (ảnh nào bị chặn, đã đổi sang ảnh nào) — để Antigravity biết nhân vật trong clip đó là ảnh nào.
- **Ví dụ thực tế:** cảnh C5 dùng ảnh neo chính bị Flow chặn chính sách người nổi tiếng, thử lại 1 lần vẫn chặn → đổi sang ảnh neo phụ (ảnh 06) → tạo được clip, duyệt.

---

## 9. Tạo clip — quy trình từng cảnh

### 9.1. Quy trình tạo 1 cảnh
1. Mở Flow project của video (đã tạo ở mục 4.4).
2. Đưa ảnh đầu vào (Ingredients): ảnh hero sản phẩm + ảnh PDP (mọi cảnh); thêm ảnh neo nhân vật (chỉ cảnh có người).
3. Dán prompt của cảnh (theo mẫu mục 6 — đã thay Product Lock, Context Lock, hành động, thời lượng).
4. Tạo clip (1 lần tạo, x1).
5. Chờ Flow tạo xong → **xem clip ngay** → kiểm tra theo mục 10.
6. Nếu đạt: tải về (mục 11), ghi vào manifest-flow.md, chuyển cảnh tiếp theo.
7. Nếu không đạt: xử lý theo mục 9.2 (retry).

### 9.2. Quy tắc tạo lại (retry)
| Lần tạo | Quy tắc |
|---|---|
| **Lần 1** | Tạo với prompt gốc (theo mẫu mục 6). |
| **Lần 2 (retry 1)** | Tạo lại với **cùng prompt** (đôi khi Flow tạo lỗi ngẫu nhiên, tạo lại thì được). |
| **Lần 3 (retry 2)** | Tạo lại với **prompt đã đổi cách tiếp cận** (đổi góc máy, đổi hành động, đổi mô tả — ví dụ: từ "cận cảnh" đổi thành "medium shot", từ "tay cầm sản phẩm" đổi thành "sản phẩm đặt trên bàn"). |
| **Sau 3 lần vẫn không được** | **Dừng tạo cảnh đó.** Dùng phương án thay thế: ảnh PDP với chuyển động nhẹ (pan/zoom) hoặc footage thật phù hợp (cảnh trám). Nếu không có phương án thay thế thì **BLOCKED** — ghi rõ lý do (không phải do thiếu footage mà do Flow không tạo được cảnh đó). |

- **Tối đa 2 retry / cảnh** (tổng 3 lần tạo / cảnh). Không tạo lại lần 4, lần 5 (tốn credit, không giải quyết được).
- **Không tạo lại clip đã đạt** — clip nào đã duyệt thì giữ nguyên, không tạo lại để "đẹp hơn" (tốn credit, rủi ro clip mới tệ hơn).
- **Ghi số lần tạo + lý do tạo lại vào manifest-flow.md** cho từng cảnh (ví dụ: "C6: v01 sai hero (thân trong suốt), v02 đúng hero (thân trắng đục) — duyệt v02").

### 9.3. Thứ tự tạo clip
- Tạo theo **thứ tự cảnh** (C1 → C8) — không tạo nhảy cóc (C1 xong rồi C8 rồi C3...).
- **C1 tạo trong scene; C2–C8 tạo ở project root** (quirk của giao diện Flow — C1 tạo trong scene, các cảnh còn lại tạo ở project root; ghi chú để không bối rối khi tìm clip).
- **Tối đa 2 job đồng thời** — không chạy 3 video cùng lúc (quá tải, dễ nhầm project).
- Tạo xong 1 cảnh thì **tải về + kiểm tra ngay** (mục 10–11) rồi mới tạo cảnh tiếp theo — không tạo hết 8 cảnh rồi mới kiểm tra (phát hiện lỗi muộn, tốn thời gian tạo lại).

### 9.4. Credit khi tạo lại
- Mỗi lần tạo (kể cả tạo lại) đều tốn credit (~15–30 credit/lần).
- **Ghi credit trước/sau vào manifest** — nếu credit gần hết thì báo lại trước khi tạo tiếp (không tạo dở rồi hết credit).
- Tạo lại nhiều lần tốn credit — **đổi cách tiếp cận ở retry 2** (mục 9.2) thay vì tạo lại cùng prompt nhiều lần.

---

## 10. Kiểm tra clip — duyệt từng clip trước khi tải

### 10.1. Kiểm tra ngay sau khi Flow tạo xong
Xem clip ngay trong Flow (không tải về rồi mới xem — xem trước, duyệt rồi mới tải).

| Mục kiểm tra | Đạt khi... | Ví dụ lỗi (đã gặp thực tế) |
|---|---|---|
| **Sản phẩm đúng hero** | Sản phẩm trong clip đúng mẫu/màu/biến thể hero (đối chiếu Product Lock + ảnh hero) | Thân máy xông TRONG SUỐT (sai hero — hero là thân TRẮNG ĐỤC) → LOẠI, tạo lại |
| **Sản phẩm không bịa thêm chi tiết** | Số cổng, số nút, hình dáng đúng thực tế | Sạc hiện 3 cổng Type-C + 1 USB (thừa 1 cổng C so với thực tế 2C+1A) → CỜ, QC soi kỹ |
| **Nhân vật đúng** | Mặt nhân vật khớp ảnh neo (không đổi mặt, không đổi người) | Mặt khác ảnh neo → LOẠI, tạo lại |
| **Nhân vật không nói / không lip-sync** | Môi nhân vật thư giãn, không cử động như đang nói | Môi mấp máy như đang nói → LOẠI, tạo lại |
| **Không có chữ trong clip** | Clip không có chữ, không có nhãn, không có giá | Clip có chữ (Flow tự sinh chữ) → LOẠI, tạo lại |
| **Không có mặt người thừa** | Chỉ có nhân vật (hoặc không có người) — không có người lạ | Flow tự thêm người thứ 2 vào cảnh → LOẠI, tạo lại |
| **Chuyển động tự nhiên** | Chuyển động mượt, không giật, không biến dạng | Chân dung tĩnh (không chuyển động) → LOẠI, tạo lại |
| **Bối cảnh khớp Context Lock** | Bối cảnh trong clip khớp bối cảnh đã khóa | Bối cảnh khác (phòng khác, ánh sáng khác) → CỜ, xem có chấp nhận được không |
| **Hành động khớp voice** | Hành động trong clip khớp câu voice của cảnh đó | Hành động khác voice → CỜ, xem có chấp nhận được không (ví dụ: C2 không thấy gương/bàn trong khung nhưng khớp voice "soi cam thường" → CHẤP NHẬN) |

### 10.2. Quyết định duyệt / loại / cờ
| Quyết định | Nghĩa | Hành động |
|---|---|---|
| **DUYỆT** | Clip đạt, dùng trong video | Tải về (mục 11), ghi vào manifest, chuyển cảnh tiếp theo |
| **LOẠI** | Clip sai nghiêm trọng (sai hero, sai mặt, có chữ, có thoại) | **Không tải về.** Tạo lại theo mục 9.2 (tối đa 2 retry) |
| **CỜ** | Clip có vấn đề nhỏ nhưng có thể chấp nhận (hoặc cần QC quyết định) | Tải về, **ghi cờ vào manifest-flow.md** (mô tả rõ vấn đề, để Antigravity + Final-QC biết) |

### 10.3. Ví dụ duyệt/loại/cờ thực tế (ngày 07/12)
- **C4 v01 (chân dung tĩnh) → LOẠI** — clip không có chuyển động, dùng bản tạo lại (C4b).
- **C6 v1 (thân trong suốt) → LOẠI** — sai hero (hero là thân trắng đục), tạo lại v02 (thân trắng đục, đúng hero) → DUYỆT v02.
- **C3 (nhãn cổng thừa) → CỜ** — clip hiện thừa 1 cổng C so với thực tế, ghi cờ vào manifest để QC soi kỹ (không loại ngay vì các phần khác đạt).
- **C5 (đổi ảnh neo) → DUYỆT + ghi chú** — ảnh neo chính bị chặn, đổi sang ảnh neo phụ, clip đạt, ghi vào manifest.
- **C2 (không thấy gương/bàn) → DUYỆT** — khung hình không có gương/bàn nhưng khớp voice ("soi cam thường"), chấp nhận.
- **C1 (gương mờ hơi ẩm) → DUYỆT** — chi tiết gương mờ khớp bối cảnh (phòng tắm ẩm), chấp nhận.

---

## 11. Tải clip về + xác minh trên máy

### 11.1. Tải clip từ Flow về máy
- Chỉ tải clip **đã duyệt** (mục 10) — không tải clip đã loại.
- Tải từng clip ngay sau khi duyệt (không đợi tạo xong hết 8 cảnh mới tải — tránh mất clip khi project lỗi).
- **Đặt tên file ngay khi tải:** `flow-canh-C[N]-v[NN].mp4` (ví dụ: `flow-canh-C1-v01.mp4`, `flow-canh-C6-v02.mp4`).
  - `C[N]` = số cảnh (C1–C8).
  - `v[NN]` = số phiên bản (v01 = lần tạo đầu, v02 = tạo lại lần 1, v03 = tạo lại lần 2).
  - **Chỉ lưu bản đã duyệt** — bản đã loại (v01 sai hero) thì xóa, không lưu (tránh nhầm bản khi upload).

### 11.2. Xác minh clip trên máy (bắt buộc — không tin vào báo cáo của trình duyệt)
Sau khi tải về, kiểm tra **từng clip** bằng công cụ dòng lệnh (ffprobe + sha256sum):
| Kiểm tra | Cách làm | Đạt khi... |
|---|---|---|
| **Định dạng video** | `ffprobe` | H.264, 1080x1920 (dọc 9:16) |
| **FPS** | `ffprobe` | Ghi FPS thực tế vào manifest (thường là 24fps — Flow không hiển thị FPS) |
| **Thời lượng** | `ffprobe` | Khớp thời lượng scaffold (C1 3s, C2 5s, C3–C4 6s, C5–C8 5s — sai số ±0,5s chấp nhận được) |
| **Kích thước file** | `ls -la` | Ghi kích thước (byte) vào manifest — phải khớp với kích thước báo cáo từ trình duyệt |
| **SHA256** | `sha256sum` | Ghi SHA256 vào manifest — dùng để đối chiếu khi upload lên Drive (xác minh file lên Drive không bị lỗi) |
| **Tổng thời lượng** | Cộng thời lượng 8 clip | Tổng ~40s (30–45s) — khớp voice |

- **Script `scripts/check-flow-clips.py`** tự động kiểm tra tất cả các mục trên cho cả folder clip (xem mục 15).
- **Không tin vào báo cáo kích thước/thời lượng từ trình duyệt** — chỉ tin vào kết quả ffprobe + sha256sum trên máy (trình duyệt có thể báo sai, file tải về có thể lỗi).

### 11.3. Vấn đề tải file — file không lưu được xuống máy
- **Hiện tượng:** trình duyệt báo đã tải nhưng file không có trên máy (hoặc file 0 byte, file lỗi).
- **Cách khắc phục đã xác minh:** mở file preview trong **tab hoàn toàn mới**, bấm "Tải xuống" trong tab đó (không bấm tải từ tab cũ).
- **Kiểm tra lại sau khi tải:** kích thước file + SHA256 + ffprobe (mục 11.2) — file tải lỗi sẽ không khớp.
- Nếu vẫn không tải được thì **báo lại** (ghi rõ clip nào, lỗi gì) — không bỏ qua clip (thiếu clip thì video thiếu cảnh).

---

## 12. Cảnh trám (filler) — tìm song song với Flow

### 12.1. Cảnh trám là gì
- **Cảnh trám (filler)** là clip ngắn tìm được trên mạng (không phải do Flow tạo) — dùng để **trám** vào video khi cần thêm hình ảnh (ví dụ: cận cảnh sản phẩm thật, góc quay khác, B-roll).
- **Flow tạo 100% clip kịch bản; cảnh trám là bổ sung** — Antigravity nhận **TẤT CẢ** clip (Flow + trám) và tự chọn đoạn nào dùng trong final.
- **Không bắt buộc phải có cảnh trám** — nếu không tìm được clip trám dùng được thì video vẫn làm được bằng clip Flow (T/R/A = 40/0/40).

### 12.2. Tìm cảnh trám — quy trình
| Vòng | Thời gian | Hành động |
|---|---|---|
| **Vòng 1** | **3–5 phút/sản phẩm** | Tìm theo từ khóa (mục 12.3), ưu tiên nguồn đã duyệt (mục 12.4) |
| **Vòng 2 (nếu thiếu)** | **Thêm 1 vòng 5 phút** | Đổi từ khóa, đổi nguồn, tìm thêm |
| **Sau 2 vòng vẫn thiếu** | Dừng | Ghi "0 clip trám dùng được" vào manifest-tram.md — **không tìm thêm** (tốn thời gian, video vẫn làm được bằng clip Flow) |

- **Tìm trám song song với Flow** (trong lúc Flow đang tạo clip thì tìm trám) — không đợi Flow xong mới tìm trám (tốn thời gian).
- **Từ khóa tìm:** tên sản phẩm + tính năng + hành động (ví dụ: son tint → "son tint Mooekiss, Mooekiss Watery Velvet swatch, son bóng tint nước review, thoa son môi căng mọng"; sạc nhanh → "sạc nhanh Baseus 100W, Baseus EnerCore CJ11 review, sạc 3 cổng Type-C, sạc nhiều thiết bị cùng lúc").

### 12.3. Nguồn tìm trám (ưu tiên theo thứ tự)
1. **Kho đã duyệt** (kho footage đã xác minh trước đó — nếu có).
2. **Seller / nhà sản xuất** (video chính thức của hãng — thường đúng SKU, chất lượng tốt).
3. **TikTok** (video của creator khác về cùng sản phẩm — kiểm tra quyền, xem mục 12.5).
4. **YouTube Shorts** (video ngắn về sản phẩm).
5. **Shopee** (video sản phẩm trên Shopee).
6. **Douyin** (video sản phẩm trên Douyin — chú ý bản quyền).

### 12.4. Tiêu chí chọn cảnh trám
| Tiêu chí | Đạt khi... |
|---|---|
| **Sản phẩm trong khung hình** | Sản phẩm hiện rõ trong clip (không phải clip chỉ nói về sản phẩm mà không thấy sản phẩm) |
| **Đúng SKU** | Sản phẩm trong clip đúng mẫu/màu/biến thể hero (không phải SKU khác) |
| **Ít người** | Hạn chế có người (tránh mặt người/giọng thật, tránh vi phạm quyền hình ảnh) |
| **Chất lượng tốt sau crop dọc** | Clip crop sang 9:16 vẫn rõ, không vỡ, không mờ |
| **Có quyền tái sử dụng thương mại** | Xem mục 12.5 — quyền không rõ thì REFERENCE_ONLY |

### 12.5. Quyền sử dụng — quan trọng nhất
- **Chỉ dùng cảnh trám có quyền tái sử dụng thương mại, đúng SKU.**
- **Quyền không rõ → REFERENCE_ONLY** — chỉ học cách quay (góc máy, ánh sáng, hành động), **không dùng trong final**. Ghi rõ "REFERENCE_ONLY" trong manifest-tram.md.
- **Không vượt paywall/DRM** để lấy clip (không dùng công cụ bẻ khóa, không tải clip từ nguồn trả phí mà không trả phí).
- **Không xóa watermark để che nguồn** — clip có watermark thì hoặc giữ nguyên watermark (nếu dùng), hoặc không dùng clip đó.
- **Không dùng clip có mặt người thật / giọng thật** (trừ khi có quyền rõ ràng) — tránh vi phạm quyền hình ảnh và giọng nói.

### 12.6. Lưu cảnh trám
- Lưu vào subfolder **`canh-tram`** của folder slot: `tram-[NN].mp4` + `manifest-tram.md`.
- **manifest-tram.md** ghi cho từng clip: nguồn (link), cảnh (clip này dùng cho cảnh nào), đoạn dùng được (từ giây nào tới giây nào), quyền sử dụng (dùng được / REFERENCE_ONLY + lý do).
- **Clip thật đã xác minh (tái sử dụng):** nếu đã có clip thật từ video trước (cùng sản phẩm, đúng SKU, đã xác minh quyền) thì ghi vào manifest-tram.md để Antigravity biết có thể dùng lại — không cần tìm mới.
- **T/R/A dự kiến:** ghi vào manifest (T = tổng timeline, R = giây footage thật dự kiến dùng (kể cả cảnh trám/filler), A = giây AI (Flow)). **Chỉ ghi nhận, KHÔNG fail/block vì tỷ lệ** — không có "tỷ lệ trám tối thiểu" hay "tỷ lệ AI tối đa". Ví dụ: 0 clip trám dùng được → T/R/A = 40/0/40 (ghi nhận, không phải lỗi).

### 12.7. Quy tắc footage thật (v2 — áp dụng khi Antigravity dựng)
- Footage thật 24fps → 30fps bằng **minterpolate** (không nhân bản khung hình).
- Clip Flow giữ đúng fps gốc nếu đã 30fps, nếu 24fps thì minterpolate.
- Ưu tiên nguồn 1080p thật, clip AI 1080p nếu công cụ cho.
- Chuyển 9:16 bằng **scale-fill + center-crop** (không kéo giãn hình).

---

## 13. Bàn giao Drive — đưa clip cho Antigravity

### 13.1. Vì sao phải qua Drive
- **Antigravity không tự tải clip Flow được** — trình duyệt của Antigravity không đăng nhập tài khoản Google, gặp lỗi 403 khi mở link Flow/Drive.
- **Clip Flow phải đi qua folder slot trên Drive** — Antigravity lấy clip từ folder slot (đường file-grant).
- **Không gửi clip qua URL** — Antigravity không tải được qua URL (lỗi 403). Phải upload file thật lên Drive.

### 13.2. Cấu trúc folder slot trên Drive
```
folder ngày 'video DD/MM/YYYY' (ví dụ: 'video 07/12/2026')
└── folder slot 'video 0h30' (ví dụ: 'video 0h30', 'video 2h30', 'video 6h30'...)
    ├── script.md                    (kịch bản thường — từ Bước 2)
    ├── script-tagged.md             (kịch bản tagged — từ Bước 2)
    ├── product.md                   (thông tin sản phẩm)
    ├── hero-[sku].png               (ảnh hero — nếu có)
    ├── storyboard-[sku].md          (bảng scaffold — mục 5.4)
    ├── flow-canh-C1-v01.mp4         (clip Flow đã duyệt)
    ├── flow-canh-C2-v01.mp4
    ├── ... (C3–C8)
    ├── manifest-flow.md             (xem mục 13.3)
    └── canh-tram/                   (subfolder cảnh trám)
        ├── tram-01.mp4
        ├── tram-02.mp4
        └── manifest-tram.md
```

### 13.3. manifest-flow.md — ghi những gì
| Mục | Nội dung |
|---|---|
| Tài khoản Flow | "Tài khoản Ultra 1" / "Tài khoản Ultra 2" (không ghi email) |
| Link project Flow | Link project của video (để tìm lại khi cần tạo lại clip) |
| Credit trước / sau | Số credit trước khi tạo clip đầu tiên, sau khi tạo xong clip cuối cùng |
| Từng clip | Tên file, thời lượng (giây), độ phân giải, FPS, kích thước (byte), SHA256, số lần tạo (v01/v02/v03), cờ (nếu có) |
| Cờ | Vấn đề của clip (ví dụ: "C3: nhãn cổng thừa — QC soi kỹ", "C5: đổi sang ảnh neo phụ do ảnh chính bị chặn") |
| T/R/A dự kiến | T = tổng timeline, R = giây footage thật, A = giây AI (chỉ ghi nhận, không fail/block) |
| Ngày / giờ | Ngày sản xuất, giờ bắt đầu / kết thúc tạo clip |

### 13.4. Quy tắc upload lên Drive
- **Chỉ upload file đã cấp qua đường file-grant** — trình duyệt chỉ upload được file đã cấp rõ ràng qua tham số `files` (file trên máy local). File mà trình duyệt tự tải về (clip Flow, PDF) thì **Drive từ chối** ("không phải file đã cấp cho task").
- **Cách upload đúng:** tải clip về máy local (mục 11) → cấp file local cho trình duyệt qua `files` → trình duyệt upload file đã cấp lên Drive.
- **Drive web không tạo được file .md** — nếu cần tạo manifest-flow.md / manifest-tram.md / storyboard trên Drive thì tạo qua **Google Tài liệu** đặt tên .md (ví dụ: tạo Google Doc tên "manifest-flow.md", dán nội dung vào).
- **Kiểm tra sau khi upload:** mở folder slot trên Drive, xác nhận đủ file (8 clip + manifest + storyboard + trám), kích thước file khớp với file local (đối chiếu SHA256 nếu cần).
- **Chỉ DONE khi mọi cảnh cần thiết có đủ nguồn, mọi nguồn đã kiểm tra và lưu Drive** — thiếu 1 clip thì chưa DONE (ghi rõ clip nào thiếu, lý do).

### 13.5. Quy tắc tải file từ Drive (khi cần lấy file về)
- **Drive hay không lưu file xuống máy** (trình duyệt báo đã tải nhưng file không có trên máy).
- **Cách khắc phục đã xác minh:** mở file preview trong **tab hoàn toàn mới**, bấm "Tải xuống" trong tab đó.
- **Kiểm tra sau khi tải:** kích thước file + SHA256 + ffprobe (mục 11.2) — file tải lỗi sẽ không khớp.

---

## 14. Lỗi thường gặp + cách xử lý

| Lỗi | Dấu hiệu | Xử lý |
|---|---|---|
| **Flow chặn ảnh nhân vật (chính sách người nổi tiếng)** | Báo lỗi khi tạo cảnh có nhân vật với ảnh neo chính | Thử lại 1 lần → đổi sang ảnh neo phụ / ảnh dự phòng (mục 8.4) |
| **Clip sai hero** | Sản phẩm trong clip sai mẫu/màu/biến thể (thân trong suốt thay vì trắng đục) | LOẠI, không tải → tạo lại (tối đa 2 retry, retry 2 đổi cách tiếp cận) |
| **Clip có chữ / nhãn thừa** | Clip có chữ, có nhãn cổng thừa, có chữ thương hiệu bịa | LOẠI nếu chữ rõ / sai nghiêm trọng; CỜ nếu lỗi nhỏ (ghi vào manifest để QC soi kỹ) |
| **Clip chân dung tĩnh (không chuyển động)** | Clip không có chuyển động, như ảnh tĩnh | LOẠI → tạo lại |
| **Clip có mặt người thừa** | Flow tự thêm người thứ 2 vào cảnh | LOẠI → tạo lại (nhắc lại "No additional people" trong prompt) |
| **Clip có thoại / lip-sync** | Nhân vật mấp máy môi như đang nói | LOẠI → tạo lại (nhắc lại "no speaking or lip-sync" trong prompt) |
| **Credit gần hết / hết** | Credit còn ít, không đủ tạo hết 8 clip | **Dừng, báo lại** — không tạo dở (thiếu clip thì video thiếu cảnh) |
| **Tài khoản Flow bị đăng xuất** | Flow yêu cầu đăng nhập lại | **Dừng, báo lại** — không tự đăng nhập mới (mục 2.4) |
| **Không tìm được cảnh trám** | 2 vòng tìm (3–5 phút + 5 phút) không có clip dùng được | Ghi "0 clip trám dùng được" — **không phải lỗi** (video làm được bằng clip Flow, T/R/A = 40/0/40) |
| **File tải về lỗi / không lưu được** | File 0 byte, file không có trên máy, SHA256 không khớp | Mở preview trong tab mới rồi tải lại (mục 11.3); kiểm tra lại SHA256 |
| **Drive từ chối upload** | Báo "không phải file đã cấp cho task" | Cấp file local qua `files` rồi upload lại (mục 13.4) — không upload file trình duyệt tự tải |
| **Cảnh tạo 3 lần vẫn không được** | Retry 2 lần vẫn lỗi | Dừng tạo cảnh đó → dùng ảnh PDP với chuyển động nhẹ / footage thật → nếu không được thì BLOCKED (ghi rõ lý do) |

---

## 15. Script kèm theo

### 15.1. `scripts/check-flow-clips.py` — Kiểm tra clip Flow đã tải
- **Dùng để:** kiểm tra folder clip Flow (đã tải về máy) có đạt chuẩn không trước khi upload lên Drive.
- **Kiểm tra:** từng clip (H.264, 1080x1920, FPS, thời lượng, kích thước, SHA256); số lượng clip (khớp số cảnh trong storyboard); tổng thời lượng (30–45s); tên file đúng quy ước (`flow-canh-C[N]-v[NN].mp4`); không thiếu cảnh nào (C1–C8 đủ).
- **Cách dùng:** `python3 check-flow-clips.py /duong/dan/folder-clip/` hoặc `python3 check-flow-clips.py /duong/dan/folder-clip/ --scenes 8 --min-duration 30 --max-duration 45`.
- **Thời lượng từng cảnh được kiểm tra mặc định** theo scaffold chuẩn **"3,5,6,6,5,5,5,5"** (C1 3s, C2 5s, C3–C4 6s, C5–C8 5s — xem mục 5.2), sai số ±0,5s. Nếu voice thực tế khác scaffold thì truyền `--expected-durations "3,5,6,6,5,5,5,5"` khác cho khớp (truyền `--expected-durations ""` để tắt kiểm tra thời lượng từng cảnh).
- **Kết quả:** PASS / FAIL + liệt kê từng lỗi (clip nào, lỗi gì). FAIL thì xử lý theo mục 14 (tạo lại clip lỗi, không upload clip lỗi lên Drive).
- **Yêu cầu:** máy đã cài `ffprobe` (thuộc bộ ffmpeg) và `sha256sum` (có sẵn trên Linux/Mac).

### 15.2. `scripts/flow-prompt.py` — Tạo prompt Flow từ bảng cảnh
- **Dùng để:** tạo prompt Flow sẵn sàng dán vào Flow, từ bảng cảnh (scaffold) + Product Lock + Context Lock.
- **Cách dùng:** chuẩn bị file JSON mô tả video (xem mẫu trong file script), chạy `python3 flow-prompt.py video.json` → in ra prompt đầy đủ cho từng cảnh (C1–C8), sẵn sàng copy-paste vào Flow.
- **Lợi ích:** không phải gõ lại khuôn prompt từng cảnh bằng tay (dễ sót phần "No human speech..." hoặc sai Product Lock); Product Lock + Context Lock dùng nguyên văn (script tự chèn vào mọi prompt).
- **Kết quả:** in prompt từng cảnh ra màn hình + lưu vào file `flow-prompts-[sku].md` (để kiểm tra lại và lưu trữ).

### 15.3. Quy tắc dùng script
- Script là **công cụ hỗ trợ kiểm tra và tạo prompt**, không thay thế kiểm tra bằng mắt ở mục 10 (mặt/sản phẩm/chuyển động/hero phải kiểm tra bằng mắt).
- Chạy `check-flow-clips.py` cho **mọi video** trước khi upload clip lên Drive — không upload clip chưa kiểm tra.
- Nếu script báo PASS nhưng kiểm tra bằng mắt phát hiện lỗi (ví dụ: sai hero, sai mặt) thì **kiểm tra bằng mắt thắng** — tạo lại clip.

---

## 16. Cần lấy từ khách hàng lúc setup (không có sẵn trong skill)

Skill này không chứa thông tin tài khoản. Khi setup cho khách hàng mới, lấy các thông tin sau từ khách hàng (chỉ lấy, không ghi sẵn giá trị thật vào skill):

| Thông tin cần lấy | Dùng để làm gì |
|---|---|
| Tài khoản Google có gói Ultra (1–2 tài khoản) | Để tạo clip bằng Flow (chỉ dùng tài khoản Ultra — xem mục 2.1) |
| Ảnh nhân vật cố định của kênh (bộ ảnh neo) | Để Flow tạo cảnh có nhân vật đúng người (xem mục 8) — ảnh là khung hình cắt từ video của khách hàng, chỉ dùng khi có quyền |
| Folder gốc trên Drive | Để lưu clip Flow + cảnh trám vào folder slot (xem mục 13) |
| Tài khoản TikTok + Showcase | Để biết sản phẩm nào đã có trong Showcase (clip làm cho sản phẩm chưa có trong Showcase thì không đăng được) |
| Quy tắc riêng của khách hàng (nếu có) | Ví dụ: số cảnh khác 8, độ dài clip khác, nguồn trám riêng — ghi đè lên quy tắc mặc định trong skill và ghi rõ đã ghi đè |

**Bảo mật:** không ghi mật khẩu, mã xác minh, hay thông tin đăng nhập vào skill hay bất kỳ file nào của bộ skill. Thông tin đăng nhập chỉ dùng lúc setup qua kênh bảo mật riêng, không lưu trong skill.

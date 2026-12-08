---
name: tiktok-lam-antigravity
description: Dựng video bằng Antigravity — mỗi video một conversation riêng, cài Voice Studio trước (health OK mới dựng), gửi 1 lệnh duy nhất (prompt v2 + kịch bản tagged + toàn bộ source từ Drive), dựng bằng Remotion + Skill Editfortiktok, voice 100% Voice Studio, preset text + LUT Action 5 35%, xuất final.mp4 đúng chuẩn, tự kiểm chứng trước khi bàn giao, tối đa 2 lượt fix. Dùng khi đã có đủ tài sản trong folder slot trên Drive (kịch bản, clip Flow, cảnh trám, manifest), trước bước Final-QC. Đầu ra: final.mp4 trong folder slot + link final + thông số thật + trạng thái QC.
---

# LÀM ANTIGRAVITY — TikTok Shop Affiliate

> **Skill này là Bước 4 trong Quy trình sản xuất (làm video).**
> Antigravity là bước dựng video cuối cùng — nhận tài sản từ Drive, tạo giọng đọc mới bằng Voice Studio, dựng timeline bằng Remotion, áp preset text + LUT, xuất final.mp4.
> Chỉ làm theo workflow mới nhất. Workflow cũ (dùng skill Antigravity v4.1 / prompt cũ, dùng chung conversation cho nhiều video, dựng khi Voice Studio chưa sẵn sàng) đã bị thay thế hoàn toàn — không dùng nữa.
> Skill này KHÔNG chứa bất kỳ thông tin tài khoản nào của khách hàng (không tên tài khoản TikTok, không email Google, không mật khẩu, không voice clone, không nhân vật, không Drive). Các giá trị thuộc về tài khoản được liệt kê ở mục 18 — lấy từ khách hàng lúc setup, không có sẵn trong skill.

---

## 0. Mục đích và vị trí trong workflow

### 0.1. Bước này làm gì
Dựng video hoàn chỉnh từ tài sản đã chuẩn bị: clip Flow + cảnh trám + kịch bản tagged → video final.mp4 (30–45s, 1080x1920, có giọng đọc Voice Studio, có chữ, có LUT, có hiệu ứng chuyển cảnh và sound effect). Antigravity là **người dựng** — nó quyết định timeline, cắt ghép, chữ, màu, và giọng đọc.

### 0.2. Khi nào chạy bước này
- Sau khi **Bước 3 (Flow + Drive)** đã đủ tài sản trong folder slot trên Drive (checklist mục 5.1 — đủ file bắt buộc, clip đã duyệt, manifest đã ghi).
- Mỗi video chạy **một lần Antigravity riêng** (một conversation riêng — xem mục 3).
- Chạy trong **Phần 2** của pipeline (sau khi Phần 1 xong: pre-flight + Gemini + Flow + trám).

### 0.3. Đầu vào của bước này (phải có đủ mới dựng)
| Đầu vào | Lấy ở đâu | Ghi chú |
|---|---|---|
| Folder slot trên Drive (đủ file) | Drive (xem skill Làm Drive) | Kịch bản, clip Flow, cảnh trám, manifest — xem checklist mục 5.1 |
| `script-tagged.md` (bản tagged) | Folder slot | **Antigravity dùng bản TAGGED** (có lệnh cảm xúc) — không dùng bản thường |
| `manifest-flow.md` + `manifest-tram.md` | Folder slot | Danh sách file thật (tên, kích thước, SHA256) — Antigravity dùng để lấy đúng file |
| Product Lock + góc video + lưu ý claim | File flow-plan / product.md của slot | Để Antigravity giữ đúng SKU, đúng góc, không claim sai |
| Tài khoản Google có gói Ultra đã đăng nhập Antigravity | Trình duyệt đã có session (xem mục 2) | Đúng 1 tài khoản — Antigravity không luân phiên (xem mục 2.1). **Không đăng nhập mới** — xem mục 2.3 |
| Giọng đọc Voice Studio đã clone sẵn | Folder backup giọng trên Drive (xem mục 4.4) | Để nạp lại giọng trong conversation mới (giọng không có sẵn trên VM mới) |

### 0.4. Đầu ra của bước này (bàn giao cho bước Final-QC)
| Đầu ra | Vị trí | Ghi chú |
|---|---|---|
| `final.mp4` | Folder slot trên Drive | Video cuối (bản đầu tiên) — đúng chuẩn xuất (mục 11) |
| Link final + thông số thật | Báo lại (chat) | Link Drive, thời lượng, độ phân giải, bitrate, FPS, số render/retry, lỗi còn lại |
| Voice master + cue sheet + transcript timestamp mới | Folder slot (hoặc theo cấu trúc Antigravity) | Giọng đọc mới + bảng cue + transcript có timestamp — dùng cho Final-QC đồng bộ A/V |
| Trạng thái QC (tự kiểm chứng) | Báo lại (chat) | Antigravity đã tự kiểm chứng những gì, còn mục nào chưa kiểm tra được |

### 0.5. Quy tắc làm việc của bước này
- **Mỗi video một conversation riêng** — không dùng chung conversation cho nhiều video (mục 3).
- **Cài Voice Studio trước, health OK rồi mới dựng** — không dựng khi Voice Studio chưa sẵn sàng (mục 4).
- **Gửi 1 lệnh duy nhất** — toàn bộ source + kịch bản tagged + prompt v2 trong 1 lệnh (mục 6). Không gửi từng phần.
- **Không dùng skill Antigravity v4.1 / prompt cũ** — dùng Skill Editfortiktok + Remotion + Voice Studio + prompt v2 (mục 6).
- **Antigravity không đăng TikTok** — công việc của Antigravity kết thúc ở final.mp4 trong folder slot. Đăng bài là bước riêng (xem skill Quy trình đăng bài).
- **Tối đa 2 lượt fix tổng / video** (tính cả lượt Final-QC) — sau 2 lượt vẫn lỗi thì báo lỗi, không đăng (mục 14).

---

## 1. Antigravity là gì — và Antigravity KHÔNG làm gì

### 1.1. Antigravity làm gì
- Antigravity (antigravity.google.com) là môi trường làm việc AI của Google: mở conversation, agent trong conversation dùng các skill đã cài (Editfortiktok, Voice Studio, Remotion) để dựng video.
- Model dùng: **"Neon High"** (tên đầy đủ có thể hiển thị là "Gemini 4 Neon High" — thấy tên đó thì chọn, không dừng hỏi).
- **"Hydrogen High" là model Gemini viết kịch bản, KHÔNG phải model Antigravity** — đừng nhầm 2 model này (Hydrogen High = viết kịch bản; Neon High = dựng video trong Antigravity).

### 1.2. Antigravity KHÔNG làm gì
| Antigravity KHÔNG làm | Ai làm thay / Cách xử lý |
|---|---|
| Không tự tải clip Flow được | Clip phải nằm trong folder slot trên Drive (xem skill Làm Drive) — Antigravity lấy từ Drive |
| Không tự tải qua URL được | Không gửi clip qua URL (lỗi 403 — trình duyệt của Antigravity không đăng nhập tài khoản Google nên không tải được file Drive qua URL) — clip phải vào Antigravity qua folder Drive slot đã import / cấp file thật qua `files` (xem skill Làm Drive mục 5) |
| Không tự có Voice Studio | Phải cài Voice Studio trong conversation mới (mục 4) |
| Không tự có giọng clone trên VM mới | Phải nạp lại giọng từ backup trên Drive (mục 4.4) |
| Không đăng TikTok | Đăng bài là bước riêng (xem skill Quy trình đăng bài) |
| Không tự quyết định SKU / góc video / claim | Người làm Antigravity ghi rõ SKU, góc, claim trong lệnh (mục 6) — Antigravity chỉ làm theo lệnh |

### 1.3. Các skill Antigravity dùng (đã cài trong conversation)
| Skill | Dùng để làm gì |
|---|---|
| **Skill Editfortiktok** | Edit toàn bộ video từ kịch bản và source (skill chính để dựng video) |
| **Remotion** | Dựng video (timeline, cắt ghép, render) — công cụ dựng bên dưới Editfortiktok |
| **Skill Voice Studio** | Tạo giọng đọc mới theo kịch bản tagged (100% voice của video) |
| **Skill Drive** (kiến thức dùng Drive) | Đọc / lấy file từ folder slot trên Drive — vẫn dùng (skill này là kiến thức chung, không phải file cụ thể) |

- **Không dùng skill Antigravity v4.1 đã cài / prompt cũ nữa** (quy tắc mới từ 05/12) — dùng Skill Editfortiktok + Remotion + Voice Studio + prompt v2 (mục 6).
- Skill Editfortiktok + Remotion + Voice Studio được cài vào Antigravity lúc setup (xem mục 18 — setup môi trường).

---

## 2. Tài khoản, project, model

### 2.1. Tài khoản Antigravity — đúng 1 tài khoản Google có gói Ultra (không luân phiên)
- Antigravity dùng **đúng 1 tài khoản Google có gói Ultra** — tài khoản Ultra chính của khách (lấy từ khách hàng lúc setup — xem mục 18). **Antigravity KHÔNG luân phiên tài khoản.**
- **Flow mới luân phiên 2 tài khoản Ultra** để chia credit — luân phiên chỉ có ở Flow, không áp dụng cho Antigravity. Đừng nhầm: Antigravity luôn dùng đúng 1 tài khoản cho mọi video.
- **Không dùng tài khoản Google gói thường (Pro) cũ** hoặc bất kỳ tài khoản nào liên quan tới tài khoản cũ.
- Trong lệnh dựng, ghi **"Tài khoản Ultra chính của khách"** (không ghi email vào lệnh). Không ghi "Tài khoản Ultra 1/2" — Antigravity chỉ dùng 1 tài khoản nên không có số 1/2.
- Antigravity và Drive dùng **cùng 1 tài khoản Ultra** (tài khoản đó làm cả Antigravity và Drive) — không dùng 2 tài khoản khác nhau cho 2 việc này.

### 2.2. Project Antigravity
- Project Antigravity lấy từ khách hàng lúc setup (xem mục 18) — **không tự tạo project mới** cho mỗi video.
- **Import folder Drive** chứa các folder ngày/video vào project (xem skill Làm Drive mục 9.2) — import 1 lần lúc setup, không import lại cho mỗi video (trừ khi folder gốc đổi).
- **Mỗi video một conversation riêng trong cùng project** — không tạo project mới cho mỗi video (chỉ tạo conversation mới).

### 2.3. Đăng nhập — CẤM đăng nhập mới
- **Chỉ dùng trình duyệt đã có session Antigravity sẵn.** Không đăng nhập mới vào Antigravity trên trình duyệt chưa có session.
- **Không tự đăng nhập mới bằng mật khẩu** — nếu phiên Antigravity hết hạn thì **báo lại** (không tự xử lý đăng nhập).
- **Chuyển tài khoản: chỉ dùng switch-account, không sign-out.** Sign-out rồi đăng nhập lại có thể kích hoạt xác minh điện thoại — cấm.
- **Xác minh Google (nếu gặp): chỉ dùng Authenticator TOTP** — "Try another way" → Google Authenticator → lấy mã 6 số từ công cụ TOTP của khách hàng. **Không bao giờ** dùng xác minh bằng chạm "Yes" trên điện thoại, mã email, hoặc mã SMS.
- **Không thử đăng nhập mới trên trình duyệt không có session** — đăng nhập mới tự động kích hoạt xác minh điện thoại của khách hàng.

---

## 3. Mỗi video một conversation riêng — quy tắc bắt buộc

### 3.1. Quy tắc
- **Mỗi video một conversation Antigravity riêng.** Không dùng chung một conversation cho nhiều video.
- Tạo **conversation MỚI** cho video này, trong project Antigravity (mục 2.2).
- **Không mở conversation mới để "fix"** khi conversation hiện tại gặp lỗi (trừ khi conversation hiện tại hỏng hoàn toàn — xem mục 16).

### 3.2. Vì sao bắt buộc
- **Tràn context:** dùng chung conversation cho nhiều video thì agent quên/lẫn video (lấy nhầm kịch bản video này sang video khác, lấy nhầm clip, nhầm SKU).
- **Voice Studio chỉ chạy trong VM của MỘT conversation cụ thể** (127.0.0.1:3900) — mỗi conversation MỚI = VM MỚI không có Voice Studio (phải cài lại — xem mục 4).
- **Lỗi lan sang video khác:** 1 video lỗi trong conversation chung có thể làm agent sửa nhầm video khác.

### 3.3. Quy tắc đặt tên conversation
- Đặt tên conversation rõ ràng để tìm lại: **`[Ngày] [Giờ] — [Tên sản phẩm ngắn]`** (ví dụ: `07/12 0h30 — Son tint Mooekiss`).
- **Không đặt tên chung chung** ("Video 1", "Test", "Mới") — tìm lại không được khi có 10 conversation/ngày.
- Ghi **link conversation** vào file theo dõi của video (để tìm lại khi cần fix).

---

## 4. Voice Studio — cài trước, health OK rồi mới dựng

### 4.1. Cài Voice Studio TRƯỚC TIÊN trong conversation mới
- Trong conversation mới, **cài Voice Studio TRƯỚC TIÊN** (trước khi gửi lệnh dựng).
- Voice Studio là skill tạo giọng đọc — cài theo hướng dẫn setup (link skill Voice Studio đã có lúc setup — xem mục 18).
- **Không gửi lệnh dựng trước khi Voice Studio sẵn sàng** — dựng khi Voice Studio chưa sẵn sàng thì video sẽ không có giọng đọc (hoặc giọng sai).

### 4.2. Kiểm tra health Voice Studio (bắt buộc)
Sau khi cài Voice Studio, kiểm tra health:
| Kiểm tra | Cách làm | Đạt khi... |
|---|---|---|
| Health | GET `http://localhost:3900/health` | Trả về `status: "ok"` |
| Models | GET `http://localhost:3900/setup/status` | Có `models_ready: true` |

- **Chỉ khi health OK mới gửi lệnh dựng.**
- **Không dựng khi Voice Studio chưa sẵn sàng.**

### 4.3. Khi health FAIL
- **Cài / khởi động lại Voice Studio TRONG conversation đó** rồi kiểm tra lại.
- **Không mở conversation mới để "fix" khi health fail** — mở conversation mới thì VM mới cũng không có Voice Studio (lại phải cài lại từ đầu).
- Nếu cài/khởi động lại 2 lần vẫn FAIL thì **báo lại** (ghi rõ lỗi health trả về, conversation nào, video nào) — không dựng khi Voice Studio chưa sẵn sàng (thiếu Voice Studio thì BLOCKED, không fallback).

### 4.4. Giọng clone — nạp lại trong conversation mới (vì VM mới không có giọng)
- **Vấn đề:** mỗi conversation = VM mới, thư mục giọng trên VM mới không chia sẻ với VM cũ. Giọng đã clone sẵn **không có sẵn** trên VM mới (chỉ có profile demo — giọng tiếng Anh, không dùng được).
- **Giải pháp (nạp lại giọng từ backup):**
  1. Lấy file backup giọng từ folder `voice-backup-[tên giọng]` trên Drive (xem skill Làm Drive mục 10): file `ref-audio.mp3` (đoạn giọng mẫu ~10–30s, sạch) + file `ref-text.txt` (văn bản của đoạn mẫu).
  2. Nạp lại giọng trong conversation mới với **cùng tên profile** như giọng gốc (không đặt tên mới — đặt tên mới thì các video sau không tìm được giọng).
  3. **Kiểm chứng bằng câu thử tiếng Việt** trước khi dựng: cho Voice Studio đọc thử 1 câu tiếng Việt → nghe thử → khớp giọng gốc thì mới dùng để dựng video.
  4. Nếu chưa có backup giọng trên Drive (lần đầu tiên): nạp giọng từ file voice-master của video trước (đoạn giọng sạch từ final đã đăng — cắt đoạn sạch ~10–30s + ref_text từ file SRT của final đó) → nạp lại → **lưu backup ngay** (ref audio + ref_text + tên/ID profile) lên Drive folder `voice-backup-[tên giọng]` để các video sau dùng chung.
- **Không clone lại giọng mới cho từng video** — dùng giọng đã clone sẵn (từ backup), không clone lại.
- **Không dùng nhầm giọng của kênh khác** — mỗi kênh có giọng riêng, không copy giọng kênh này sang kênh khác.

### 4.5. Quy tắc Voice Studio trong conversation
- Voice Studio chỉ chạy trong **một conversation's VM** (127.0.0.1:3900) — không chạy Voice Studio ở 2 conversation cùng lúc (port xung đột).
- **Không chạy 2 conversation Antigravity cùng lúc** nếu cả 2 đều cần Voice Studio (chỉ 1 conversation dùng Voice Studio tại 1 thời điểm).
- Nếu conversation A đang dùng Voice Studio thì conversation B phải **chờ** (hoặc làm phần không cần Voice Studio trước: kiểm tra media, lập timeline sơ bộ).

---

## 5. Đầu vào — kiểm tra trước khi gửi lệnh dựng

### 5.1. Checklist folder slot (kiểm tra trước khi gửi lệnh)
| File | Bắt buộc? | Ghi chú |
|---|---|---|
| `script-tagged.md` | ✅ Bắt buộc | Kịch bản tagged (cho Antigravity) — **không dùng script.md thường** |
| `script.md` | ✅ Bắt buộc | Kịch bản thường (để đối chiếu — Antigravity không dùng bản này để dựng) |
| `product.md` | ✅ Bắt buộc | Thông tin sản phẩm + SKU hero |
| `hero-[sku].png` | ✅ Bắt buộc | Ảnh hero đúng SKU |
| `storyboard-[sku].md` | ✅ Bắt buộc | Bảng scaffold cảnh |
| `flow-canh-C1.mp4` … `flow-canh-C[N].mp4` | ✅ Bắt buộc | Đủ số cảnh theo kịch bản — số clip = số cảnh trong kịch bản, không ép 8 cảnh |
| `manifest-flow.md` | ✅ Bắt buộc | Danh sách clip thật (tên, kích thước, SHA256) |
| `canh-tram/` + `manifest-tram.md` | ✅ Bắt buộc (tạo sẵn) | Subfolder phải có, kể cả khi không có clip trám |
| `canh-tram/tram-[NN].mp4` | ⚠️ Nếu có | Clip trám dùng được (nếu không có thì ghi "0 clip trám dùng được") |

- **Chỉ gửi lệnh dựng khi đủ file bắt buộc** — thiếu file bắt buộc thì chưa dựng (ghi rõ file nào thiếu, lý do).
- **Script `scripts/check-antigravity-command.py`** kiểm tra lệnh dựng đã đủ thành phần chưa trước khi gửi (xem mục 17).

### 5.2. Kiểm tra file thật (không tin vào tên file)
- **Mở folder slot trên Drive, đếm file, xem kích thước** — xác nhận file thật có trên Drive (không phải chỉ có tên trong manifest).
- **Đối chiếu SHA256** (nếu có) — file trên Drive phải khớp SHA256 trong manifest (không khớp = file lỗi / nhầm bản).
- **Không gửi lệnh khi file chưa lên Drive** — Antigravity không lấy được file chưa upload (lỗi 403 / không tìm thấy file).

---

## 6. Lệnh dựng một-shot — prompt v2 + cách lắp lệnh

### 6.1. Prompt v2 (NGUYÊN VĂN, không sửa chữ nào)

```
Đây là source và kịch bản tôi đã gửi cho bạn. Sử dụng Skill Editfortiktok để edit toàn bộ video từ kịch bản và source tôi cung cấp. Sử dụng Remotion để dựng video và Skill Voice Studio để tạo giọng đọc mới theo kịch bản, có nhấn nhá, ngắt nghỉ và tốc độ phù hợp với hình ảnh. Tắt hoàn toàn âm thanh gốc của Flow và footage thật. Tuân thủ tuyệt đối preset text căn giữa, Stroke đen, Shadow đen, LUT Action 5 cường độ 35% và thông số xuất video trong Skill. edit video phải thêm đầy đủ các hiệu ứng chuyển cảnh, sound effect, cảnh trám ,..... Tự kiểm chứng toàn bộ video sau khi render. Nếu phát hiện lỗi thì sửa lại trước khi bàn giao file final.mp4.
```

### 6.2. Cách lắp lệnh một-shot (gửi trong conversation riêng, workspace riêng cho video này)
Lệnh dựng gồm **4 phần**, gửi trong **MỘT LỆNH DUY NHẤT** (không gửi từng phần):

```
[PHẦN 1 — Thông tin video]
Dùng Skill Editfortiktok để dựng và xuất video TikTok Shop Affiliate [Tên sản phẩm đầy đủ], [LOẠI SLOT: TỐI ƯU HOA HỒNG / EVENT + tên sự kiện], [Ngày] slot [Giờ]. Tài khoản Ultra [tài khoản Ultra chính của khách — Antigravity dùng đúng 1 tài khoản, không luân phiên], model Neon High (Gemini 4 Neon High). Nguồn tại Drive [folder gốc] / [folder ngày] / [folder slot], ID/link [ĐIỀN THỰC TẾ]. Chỉ sử dụng nguồn đã kiểm chứng trong folder này; không tải nguồn ngoài, không đổi quyền chia sẻ.

[PHẦN 2 — Manifest: danh sách file thật]
Manifest: [ĐIỀN TÊN FILE THỰC TẾ — clip thật (nếu có, REFERENCE_ONLY, mute); clip Flow theo manifest-flow.md (audio Flow mute); tram-[NN].mp4 trong subfolder 'canh-tram' = cảnh trám thật bổ sung (REFERENCE_ONLY, mute); hero = ảnh hero đúng SKU; pdp = ảnh PDP; script-tagged.md = kịch bản voice đã chốt ĐÃ GẮN LỆNH CẢM XÚC]. Nguồn tùy chọn thiếu: [ghi rõ nếu thiếu].

[PHẦN 3 — Góc video + kịch bản + tính năng + lưu ý claim]
Góc video slot này (PHẢI khác góc cũ): [TÊN GÓC — mô tả tình huống + demo cụ thể]
Góc cũ (KHÔNG dùng lại): [liệt kê các góc đã làm trước đó cho cùng sản phẩm].

Kịch bản đầy đủ (voice ~40s ĐÃ GẮN LỆNH CẢM XÚC, [mô tả giọng: giọng nữ/miền Bắc/tuổi, tự nhiên/ấm áp — lấy từ khách hàng lúc setup]):
[DÁN VOICE TAGGED THỰC TẾ ĐÃ CHỐT TẠI ĐÂY, kèm nhịp AIDA]

Tính năng chỉ từ PDP (không bịa): [liệt kê tính năng PDP đã xác minh, đúng từng chữ].
Lưu ý claim:
- [tính năng nào KHÔNG được nói / từ nào KHÔNG được dùng / SKU nào KHÔNG được nhầm — ghi cụ thể]
- Không mặt/giọng người thật. Nhân vật cố định của kênh (chỉ cảnh có người).
- Hero SKU: [SKU hero chính xác]. Không dao/lưỡi/vật sắc/vũ khí/lửa.
- Giá: [giá live + dạng CHE nếu nhắc giá — CHỈ dùng dạng CHE (masked) nếu nhắc giá; KHÔNG viết giá chính xác].

[PHẦN 4 — Prompt v2 nguyên văn + bước thực hiện]
"[DÁN PROMPT V2 NGUYÊN VĂN Ở MỤC 6.1 TẠI ĐÂY]"

Thực hiện (theo prompt trên + chuẩn kỹ thuật trong Skill):
1. Kiểm tra media, mapping cảnh, quyền truy cập. Dùng template Remotion đã duyệt; workspace riêng; không cài lại dependency không cần thiết. Thiếu nguồn thiết yếu thì báo đúng file/cảnh, không bịa.
2. Lập timeline sơ bộ theo kịch bản; thực hiện bước Voice Studio TRƯỚC khi chốt timeline và timestamp chữ. Dựng timeline theo lời thoại mới thực tế. Hook rõ 0–3s. Ưu tiên footage thật hợp lệ cho hook/demo; Flow + cảnh trám bổ sung; KHÔNG có cổng tỷ lệ — chỉ ghi T/R/A thực tế vào manifest. Cắt theo ý thoại/hành động; hard cut mặc định. Giữ đúng SKU, nhân vật, màu sắc. Crop 9:16 không kéo méo. Không ép dùng mọi file.
3. Áp TEXT-PRESET: HighlightText và SpokenSubtitle căn giữa tuyệt đối x=540, y=390/1490, trắng/vàng, BẮT BUỘC Stroke đen VÀ Shadow đen cho cả hai lớp (thiếu một là QC FAIL). Áp Action 5.cube đúng 35% (hoặc Action5-35.cube ở 100%) TRƯỚC text, không áp hai lần; preview màu da/SKU. Chữ render sau LUT. Thêm đầy đủ hiệu ứng chuyển cảnh, sound effect, cảnh trám theo prompt.
4. BẮT BUỘC dùng skill Voice Studio tạo 100% voice theo kịch bản đã duyệt (BẢN ĐÃ GẮN LỆNH), giọng nữ Việt tự nhiên/cảm xúc, ngắt nghỉ/nhấn nhá theo ngữ nghĩa, KHÔNG tham chiếu/bắt chước giọng Flow. Lập cue sheet, đo voice thực tế rồi chỉnh timeline; dùng B-roll nếu lệch khẩu hình. Mute TẤT CẢ audio Flow/REAL/cảnh trám; chỉ track Voice Studio, không nhạc/SFX. Lưu voice master, cue sheet, preset, transcript timestamp mới. Thiếu Voice Studio hoặc preset hợp lệ thì BLOCKED, không fallback.
5. Preview rồi render MP4 H.264 1080x1920 30fps CFR yuv420p BT.709 SDR, bitrate VBR mục tiêu 15 Mbps, AAC-LC 44.1kHz stereo 192–200kbps, faststart, 30–45s. Tắt AI UHD/deblur/optical flow.
6. Kiểm tra metadata bằng ffprobe, xem/nghe final, kiểm tra LUT 35%, mapping chỉ Voice Studio, text theo TEXT-PRESET, T/R/A thực tế, chính sách TikTok, SKU/nhân vật, chữ, safe zone, audio, khung đen, thời lượng, giá và CTA. Lưu final đạt vào đúng folder Drive; không ghi đè bản đã duyệt. Mở lại file Drive để xác minh. Trả link final, thông số thật, trạng thái QC, thời gian, số render/retry và lỗi còn lại. Không đăng TikTok. Nếu không thể kiểm tra mục nào, báo rõ, không đánh dấu đạt giả.
Nếu Antigravity báo lỗi: mô tả đúng lỗi cho Antigravity và bảo nó tự sửa (quy tắc user 19/11). Tối đa 2 lượt fix tổng/video (tính cả lượt Final-QC). Sau 2 lượt vẫn lỗi → BÁO LỖI, không đăng.
```

### 6.3. Quy tắc lắp lệnh
- **Điền [THỰC TẾ] bằng dữ kiện thật** (tên file thật, ID/link Drive thật, voice tagged thật, giá live thật) — không để nguyên [THỰC TẾ] trong lệnh gửi đi.
- **Dán voice tagged ĐẦY ĐỦ** (toàn bộ kịch bản tagged, kèm nhịp AIDA) — không dán tóm tắt, không dán 1 đoạn.
- **Kịch bản gửi Antigravity là bản TAGGED** (`script-tagged.md`) — Flow dùng bản thường, Antigravity dùng bản tagged. Không gửi nhầm.
- **Prompt v2 dán NGUYÊN VĂN** (mục 6.1) — không sửa chữ nào, không tóm tắt.
- **Chạy script kiểm tra lệnh** (`scripts/check-antigravity-command.py`) trước khi gửi (xem mục 17) — kiểm tra lệnh đã đủ thành phần chưa, có nội dung cấm không.
- **Gửi 1 lệnh duy nhất** — không gửi từng phần (Antigravity dễ quên / lẫn source khi gửi nhiều lệnh rời).
- **Không dùng skill Antigravity v4.1 / prompt cũ** — chỉ dùng prompt v2 + Skill Editfortiktok + Remotion + Voice Studio.

---

## 7. Antigravity dựng video — các bước bên trong

### 7.1. Kiểm tra media, mapping cảnh, quyền truy cập
- Antigravity kiểm tra: file nào có trong folder slot, file nào thiếu, file nào không mở được, quyền truy cập Drive.
- Dùng **template Remotion đã duyệt**; workspace riêng cho video này; không cài lại dependency không cần thiết.
- **Thiếu nguồn thiết yếu thì báo đúng file/cảnh, không bịa** — Antigravity không được tự bịa source thay thế (ví dụ: thiếu clip C5 thì báo "thiếu clip C5", không tự tạo clip khác thay thế mà không hỏi).

### 7.2. Lập timeline — Voice Studio TRƯỚC khi chốt timeline
- **Thực hiện bước Voice Studio TRƯỚC khi chốt timeline và timestamp chữ** — vì timeline và timestamp chữ phải theo **giọng đọc mới thực tế** (giọng Voice Studio tạo ra), không theo giọng tưởng tượng.
- Lập timeline sơ bộ theo kịch bản → tạo voice bằng Voice Studio → **đo voice thực tế** (thời lượng từng câu) → chỉnh timeline theo voice thực tế.
- **Hook rõ 0–3s** — 3 giây đầu phải giữ chân người xem (theo kịch bản hook).
- **Ưu tiên footage thật hợp lệ cho hook/demo** (nếu có clip thật dùng được) — Flow + cảnh trám bổ sung.
- **KHÔNG có cổng tỷ lệ** — chỉ ghi T/R/A thực tế vào manifest (không fail/block vì tỷ lệ).
- **Cắt theo ý thoại/hành động; hard cut mặc định** — không dùng hiệu ứng chuyển cảnh rườm rà (trừ khi prompt yêu cầu).
- **Giữ đúng SKU, nhân vật, màu sắc** — không đổi SKU, không đổi nhân vật, không đổi màu sản phẩm.
- **Crop 9:16 không kéo méo** — scale-fill + center-crop, không stretch.
- **Không ép dùng mọi file** — file nào không phù hợp thì không dùng (không cố nhét hết clip vào video).
- **Dùng B-roll nếu lệch khẩu hình** — nếu giọng đọc không khớp khẩu hình nhân vật thì chèn B-roll (cảnh sản phẩm) che đoạn lệch.

### 7.3. Áp preset text + LUT (xem chi tiết mục 8–9)
- Áp TEXT-PRESET (HighlightText + SpokenSubtitle, căn giữa, Stroke đen + Shadow đen bắt buộc).
- Áp LUT Action 5 đúng 35% TRƯỚC text, không áp hai lần.
- Chữ render sau LUT.
- Thêm đầy đủ hiệu ứng chuyển cảnh, sound effect, cảnh trám theo prompt.

### 7.4. Voice Studio — tạo 100% voice (xem chi tiết mục 10)
- Dùng skill Voice Studio tạo 100% voice theo kịch bản đã duyệt (BẢN TAGGED).
- Mute TẤT CẢ audio Flow/REAL/cảnh trám; chỉ track Voice Studio, không nhạc/SFX.
- Lưu voice master, cue sheet, preset, transcript timestamp mới.
- Thiếu Voice Studio hoặc preset hợp lệ thì BLOCKED, không fallback.

### 7.5. Preview rồi render (xem chi tiết mục 11)
- Preview trước khi render (xem thử timeline, chữ, LUT, voice).
- Render MP4 đúng chuẩn xuất (H.264 1080x1920 30fps CFR, 15 Mbps VBR, AAC-LC 44.1kHz stereo 192–200kbps, faststart, 30–45s).
- Tắt AI UHD/deblur/optical flow.

---

## 8. Preset text — thông số chính xác (bắt buộc)

### 8.1. Vị trí và kích thước
| Thông số | HighlightText | SpokenSubtitle |
|---|---|---|
| **Vị trí** | Căn giữa tuyệt đối, x=540, y=390 | Căn giữa tuyệt đối, x=540, y=1490 |
| **Chiều rộng tối đa** | 820px | 820px |
| **Font** | Be Vietnam Pro ExtraBold 76px (→58px nếu dài) | Noto Serif Bold 54px (→44px nếu dài) |
| **Màu chữ** | Trắng #FFFFFF, từ khóa vàng #FFD633 | Trắng #FFFFFF (theo preset) |
| **Stroke** | **Đen 5px — BẮT BUỘC** | **Đen 4px — BẮT BUỘC** |
| **Shadow** | **0px 4px 6px rgba(0,0,0,0.8) — BẮT BUỘC** | **0px 3px 4px rgba(0,0,0,0.8) — BẮT BUỘC** |

### 8.2. Quy tắc bắt buộc
- **BẮT BUỘC cả Stroke VÀ Shadow cho mọi glyph (mọi ký tự)** — thiếu một trong hai là **QC FAIL** (không phải NOTE, là FAIL).
- **Chữ render sau LUT** — LUT áp trước, chữ vẽ sau (chữ không bị LUT làm đổi màu).
- **Không che mặt/sản phẩm** — chữ không được che mặt nhân vật hoặc sản phẩm chính.
- **Tránh vùng caption/giỏ hàng/nút phải** — chữ không được nằm ở vùng TikTok hiển thị caption, giỏ hàng, nút tương tác bên phải (người xem không đọc được / bị che).
- **Hook text, giá, CTA không chồng chữ** — các dòng chữ không được chồng lên nhau (mỗi dòng chữ hiện riêng, không đè lên dòng khác).
- **TRƯỚC/SAU chỉ với demo thật, cùng điều kiện** — nếu video có so sánh trước/sau thì phải là demo thật, cùng điều kiện quay (không ghép 2 ảnh khác điều kiện).

### 8.3. Kiểm tra preset text (lúc Final-QC)
- Mở final, xem từng khung hình có chữ: chữ có Stroke đen không? Có Shadow đen không? Chữ có bị LUT làm đổi màu không? Chữ có che mặt/sản phẩm không? Chữ có nằm vùng caption/giỏ hàng không?
- **Thiếu Stroke hoặc thiếu Shadow ở bất kỳ khung hình nào → QC FAIL** (không phải NOTE).

---

## 9. LUT Action 5 — cường độ 35% (bắt buộc)

### 9.1. Quy tắc áp LUT
- **Áp Action 5.cube đúng 35%** (hoặc Action5-35.cube ở 100% — 2 cách nói cùng 1 kết quả: LUT Action 5 ở cường độ 35%).
- **Áp LUT TRƯỚC text, không áp hai lần** — LUT áp 1 lần duy nhất, trước khi vẽ chữ (chữ render sau LUT — xem mục 8.2).
- **Preview màu da/SKU sau khi áp LUT** — kiểm tra màu da nhân vật và màu sản phẩm sau LUT có tự nhiên không (LUT làm da bị ám màu / sản phẩm đổi màu thì báo lại).

### 9.2. Kiểm tra LUT (lúc Final-QC)
- Mở final, xem màu tổng thể: màu có đúng LUT Action 5 35% không? (So sánh với video đã duyệt trước đó — màu phải nhất quán.)
- **LUT sai cường độ (không phải 35%) hoặc áp 2 lần → QC FAIL.**
- **LUT làm da bị ám màu / sản phẩm đổi màu nghiêm trọng → QC FAIL** (hoặc NOTE nếu nhẹ — do Final-QC quyết định).

---

## 10. Voice — 100% Voice Studio, mute tất cả audio nguồn

### 10.1. Voice Studio tạo 100% voice
- **BẮT BUỘC dùng skill Voice Studio tạo 100% voice** theo kịch bản đã duyệt (BẢN TAGGED — có lệnh cảm xúc).
- Giọng đọc: giọng Việt tự nhiên/cảm xúc (giọng đã clone sẵn của kênh — xem mục 4.4), ngắt nghỉ/nhấn nhá theo ngữ nghĩa trong kịch bản tagged.
- **KHÔNG tham chiếu/bắt chước giọng Flow** — giọng Flow (nếu có trong clip) là giọng AI khác, không phải giọng của kênh. Voice Studio tạo giọng mới hoàn toàn, không bắt chước giọng Flow.
- **Lập cue sheet** (bảng cue: câu nào, từ giây nào tới giây nào) → đo voice thực tế → chỉnh timeline theo voice thực tế (xem mục 7.2).
- **Lưu voice master, cue sheet, preset, transcript timestamp mới** (transcript có timestamp của giọng mới — dùng cho Final-QC đồng bộ A/V).

### 10.2. Mute tất cả audio nguồn
- **Mute TẤT CẢ audio Flow / REAL / cảnh trám** — clip Flow có âm thanh gốc (tiếng sản phẩm, tiếng môi trường) thì tắt hết.
- **Chỉ track Voice Studio** — video chỉ có 1 track audio: giọng đọc Voice Studio.
- **Không nhạc/SFX** — không thêm nhạc nền, không thêm sound effect vào track audio (sound effect trong prompt v2 là hiệu ứng hình ảnh/chuyển cảnh, không phải nhạc nền — video chỉ có giọng đọc, không có nhạc).
- **Không hai giọng chồng** — không để giọng Flow và giọng Voice Studio chồng lên nhau (kiểm tra project/mapping, không chỉ đếm stream audio).

### 10.3. Chuẩn âm thanh voice
- **Normalize −16 LUFS** (độ lớn trung bình của giọng đọc).
- **True peak ≤ −1 dBTP** (đỉnh thật không vượt −1 dBTP — tránh vỡ tiếng).
- −16 LUFS / true peak ≤ −1 dBTP là **tham khảo** lúc Final-QC (không phải cổng FAIL cứng — nếu voice rõ và ASR đầy đủ thì bitrate thấp hơn mục tiêu là NOTE, không phải FAIL — xem mục 15).
- **Thiếu Voice Studio hoặc preset hợp lệ thì BLOCKED, không fallback** — không có giọng đọc thì không dựng video (không dùng giọng Flow thay thế, không dùng giọng TTS khác thay thế).

---

## 11. Thông số xuất video (render) — chuẩn bắt buộc

| Thông số | Giá trị | Ghi chú |
|---|---|---|
| **Định dạng** | MP4 | Container MP4 |
| **Video codec** | H.264 | — |
| **Độ phân giải** | 1080x1920 (dọc 9:16) | — |
| **FPS** | 30fps CFR (constant frame rate) | CFR — không dùng VFR (variable frame rate) |
| **Màu** | yuv420p, BT.709, SDR | — |
| **Bitrate video** | VBR mục tiêu 15 Mbps (cho phép 12–18 Mbps, tức 15 Mbps ±20%) | VBR (variable bitrate), mục tiêu 15 Mbps — ngoài 12–18 Mbps là FAIL ở script `verify-final.py` (mục 17.2) |
| **Audio codec** | AAC-LC | — |
| **Audio** | 44.1kHz, stereo, 192–200 kbps | Bitrate audio mục tiêu 192–200 kbps |
| **Faststart** | Bật (moov trước mdat) | Để video phát ngay khi tải (không chờ tải hết) |
| **Thời lượng** | 30–45 giây | Khớp voice (~40s) |
| **AI UHD / deblur / optical flow** | **TẮT** | Không bật các tính năng AI nâng cấp hình ảnh (làm sai màu / sai chuyển động) |

### 11.1. Quy tắc render
- **Preview trước khi render** — xem thử timeline, chữ, LUT, voice (mục 7.5) rồi mới render.
- **Render 1 lần, kiểm tra rồi mới render lại** (nếu cần) — không render nhiều bản cùng lúc (tốn thời gian, khó biết bản nào mới nhất).
- **Tên file render:** `final.mp4` (bản đầu tiên). Bản sửa sau Final-QC: `final_v02.mp4` (không ghi đè `final.mp4`).
- **Lưu final vào đúng folder slot trên Drive** (không lưu ở folder khác, không lưu ở folder gốc).

---

## 12. Tự kiểm chứng của Antigravity — trước khi bàn giao final

Sau khi render xong, Antigravity **tự kiểm chứng toàn bộ video** trước khi bàn giao. Nếu phát hiện lỗi thì sửa lại trước khi bàn giao file final.mp4.

### 12.1. Checklist tự kiểm chứng (Antigravity phải làm)
| Mục kiểm tra | Cách làm |
|---|---|
| **Metadata** | Kiểm tra bằng ffprobe (độ phân giải, FPS, codec, bitrate, thời lượng — khớp mục 11) |
| **Xem/nghe final** | Xem/nghe TOÀN BỘ final (không chỉ thumbnail/keyframe) |
| **LUT 35%** | Kiểm tra LUT Action 5 đúng 35% (mục 9) |
| **Mapping audio** | Kiểm tra project/mapping — audio CHỈ Voice Studio (không chỉ đếm stream) |
| **Text theo TEXT-PRESET** | Kiểm tra chữ theo preset (mục 8 — Stroke + Shadow bắt buộc) |
| **T/R/A thực tế** | Đo T/R/A trên timeline final (theo khung hình, không phải độ dài file nguồn) |
| **Chính sách TikTok** | Kiểm tra video có vi phạm chính sách TikTok không (vật nguy hiểm, hàng giả, từ tuyệt đối, mặt/giọng thật/trẻ em) |
| **SKU / nhân vật** | Kiểm tra đúng SKU hero, đúng nhân vật (không đổi SKU, không đổi mặt) |
| **Chữ** | Kiểm tra chữ không chồng, không che mặt/sản phẩm, không nằm vùng caption/giỏ hàng |
| **Safe zone** | Kiểm tra nội dung quan trọng nằm trong safe zone (không bị UI TikTok che) |
| **Audio** | Kiểm tra audio chỉ có giọng Voice Studio, không nhạc/SFX, không hai giọng chồng |
| **Khung đen** | Kiểm tra không có khung đen / khoảng chết / cắt vụng |
| **Thời lượng** | Kiểm tra 30–45s |
| **Giá và CTA** | Kiểm tra giá (nếu có) chỉ dạng CHE, CTA đúng kịch bản |

### 12.2. Quy tắc tự kiểm chứng
- **Nếu không thể kiểm tra mục nào, báo rõ, không đánh dấu đạt giả** — ví dụ: không xem được final thì báo "chưa xem được final", không ghi "đã kiểm tra đạt".
- **Nếu phát hiện lỗi thì sửa lại trước khi bàn giao** — không bàn giao final có lỗi đã biết.
- **Trả link final, thông số thật, trạng thái QC, thời gian, số render/retry và lỗi còn lại** — báo cáo đầy đủ, không báo cáo chung chung ("xong rồi", "đạt rồi").
- **Không đăng TikTok** — công việc của Antigravity kết thúc ở final.mp4.
- **Mở lại file Drive để xác minh** — sau khi lưu final lên Drive, mở lại file trên Drive để xác nhận đúng ID/folder/version/size/phát được (không tin vào báo cáo "đã lưu xong").

---

## 13. Nhận final — xác minh trên máy trước khi Final-QC

### 13.1. Tải final về máy + xác minh (bắt buộc — không tin vào báo cáo của Antigravity)
Sau khi Antigravity báo đã xong final, **tải final.mp4 về máy local** (xem skill Làm Drive mục 6 — mở preview trong tab mới rồi tải) và xác minh:

| Kiểm tra | Cách làm | Đạt khi... |
|---|---|---|
| **File có trên máy** | `ls -la` | File có, kích thước > 0 (final ~50–100 MB, tùy thời lượng/bitrate) |
| **SHA256** | `sha256sum` | Ghi SHA256 vào file theo dõi (để đối chiếu khi upload lại / khi đăng) |
| **Thông số video** | `ffprobe` (script `scripts/verify-final.py` — xem mục 17) | H.264, 1080x1920, 30fps CFR, yuv420p, BT.709, 15 Mbps (cho phép 12–18 Mbps), AAC-LC 44.1kHz stereo 192–200kbps, 30–45s, faststart |
| **Decode không lỗi** | `ffmpeg -xerror -i final.mp4 -f null -` | Không báo lỗi decode (file không lỗi, không hỏng) |
| **Xem/nghe final** | Mở video, xem/nghe toàn bộ | Hook rõ, đúng SKU, đúng nhân vật, chữ có Stroke + Shadow, LUT đúng, audio chỉ giọng Voice Studio |

- **Không tin vào lời khai Antigravity thay kiểm tra thực tế** — Antigravity báo "đạt" không có nghĩa là final đạt. Phải tự kiểm tra bằng ffprobe + xem/nghe trên máy.
- **Dùng kết quả đo đã lưu nếu hash đúng file và đủ bằng chứng** — nếu Antigravity đã đo và SHA256 khớp file trên máy thì dùng kết quả đó (không đo lại). Nếu SHA256 không khớp thì đo lại từ đầu.

### 13.2. Lưu final vào folder slot (nếu Antigravity chưa lưu)
- Nếu Antigravity đã lưu final vào folder slot trên Drive thì **mở Drive xác minh** (đúng folder slot, đúng tên `final.mp4`, kích thước khớp file local, mở được).
- Nếu Antigravity chưa lưu (chỉ báo link tạm) thì **tải final về máy local → cấp file local qua `files` → upload lên folder slot** (xem skill Làm Drive mục 5).
- **Không ghi đè bản đã duyệt** — final mới (sau fix) lưu thành `final_v02.mp4` (không ghi đè `final.mp4`).

---

## 14. Vòng sửa lỗi (fix) — tối đa 2 lượt tổng / video

### 14.1. Quy tắc fix
- **Tối đa 2 lượt fix tổng cho video** (tính cả lượt đã dùng ở Antigravity nếu cùng chu kỳ + lượt Final-QC) — **không reset khi đổi chat** (đổi conversation Antigravity không reset số lượt fix).
- **Gửi Antigravity một lệnh gom lỗi:** slot, version, timestamp, cổng QC, bằng chứng, kết quả cần sửa — **giữ phần đạt, không tự thay claim/SKU** (chỉ sửa phần lỗi, không sửa phần đã đạt).
- **Kiểm tra lại toàn bộ cổng trên bản mới** (không chỉ kiểm tra phần đã sửa — bản mới có thể lỗi ở phần khác).
- **Tái sử dụng bằng chứng chỉ khi phần tương ứng không đổi** (ví dụ: chỉ sửa chữ thì không cần đo lại audio — nhưng phải kiểm tra lại chữ và LUT).

### 14.2. Khi Antigravity báo lỗi (trong lúc dựng)
- **Mô tả đúng lỗi đó cho Antigravity và bảo nó tự sửa** (quy tắc user 19/11) — không tự sửa thay Antigravity (không sửa file project của Antigravity bằng tay).
- Gửi lỗi đúng nguyên văn (copy lỗi Antigravity báo) + yêu cầu Antigravity tự sửa.
- **Tính vào 2 lượt fix tổng** — mỗi lần Antigravity sửa lỗi là 1 lượt fix.

### 14.3. Hết 2 lượt vẫn lỗi
- **BÁO LỖI, giữ file/log, không đăng** — ghi rõ lỗi còn lại, đã fix 2 lượt, không đăng video này.
- **Các video khác tiếp tục độc lập** — 1 video lỗi không dừng các video khác (mỗi video có conversation riêng, fix riêng).
- **Không hạ chuẩn để đủ số lượng** — video lỗi thì báo lỗi, không đăng video lỗi cho đủ 10 video/ngày.

### 14.4. Ví dụ fix thực tế (ngày 07/12)
- 2h30: fix 1/2 (sửa lỗi final, còn 1 lượt dự phòng).
- 6h30: fix 1/2.
- 11h30: fix 1/2.
- 15h30: fix 1/2.
- Các slot còn lại: 0/2 (đạt ngay lần đầu, không cần fix).

---

## 15. Bàn giao cho Final-QC — 6 cổng (tóm tắt)

Sau khi Antigravity bàn giao final.mp4, chạy **Final-QC v4.1** (6 cổng — chi tiết đầy đủ trong skill Final-QC, chỉ tóm tắt ở đây):

| Cổng | Kiểm tra gì | FAIL khi... |
|---|---|---|
| **1. Kỹ thuật** | ffprobe JSON + `ffmpeg -xerror -i final.mp4 -f null -` | Sai định dạng / độ phân giải / FPS / codec / bitrate / thời lượng; decode lỗi |
| **2. Hình và âm** | Xem/nghe TOÀN BỘ final | Hook không rõ; sai SKU; sai nhân vật; khung đen/khoảng chết/cắt vụng; vật nguy hiểm; mặt/giọng thật/trẻ em; text thiếu Stroke/Shadow; LUT sai 35%; audio có nhạc/SFX/hai giọng chồng |
| **3. Đồng bộ A/V (bắt buộc)** | Trích audio → faster-whisper ASR → SRT có timestamp → đối chiếu từng câu với khung hình + transcript Voice Studio | Câu thoại không khớp hình ảnh tại đúng giây đó |
| **4. Thương mại và tuân thủ** | Đối chiếu từng cảnh với PDP; claim đúng PDP từng chữ; không tuyệt đối; giá chỉ dạng CHE khi đã xác minh; T/R/A thực tế (chỉ ghi nhận, không fail vì tỷ lệ) | Claim sai PDP; từ tuyệt đối; giá chính xác; T/R/A không xác minh được |
| **5. Sửa lỗi và lưu Drive** | Gửi Antigravity 1 lệnh gom lỗi; tối đa 2 lượt fix tổng; lưu PDP, kịch bản, phiếu QC, SRT, bảng đồng bộ cạnh final; mở lại Drive xác minh | Hết 2 lượt vẫn lỗi; file trên Drive không xác minh được |
| **6. Báo cáo** | Lập phiếu QC từng video (theo mẫu phiếu QC); tổng hợp đủ 10 slot kể cả thiếu/fix/lỗi | Bịa số; lấy ngày khác thay; không ghi nguồn/thời điểm đo |

- **Trạng thái video:** CHƯA CÓ FINAL → ĐANG QC → ĐANG FIX (1/2) → BLOCKED (thiếu quyền/nguồn/công cụ) → BÁO LỖI (hết lượt sửa) → **ĐẠT — SẴN SÀNG ĐĂNG**. Chỉ ĐẠT sau tất cả cổng và xác minh Drive.
- **Audio bitrate dưới mục tiêu là NOTE, không phải FAIL** (khi voice rõ và ASR đầy đủ) — ví dụ: audio 194 kbps (dưới 200 kbps) nhưng voice rõ, ASR đầy đủ → NOTE, không FAIL.
- **Chỉ ĐẠT sau tất cả cổng** — không ĐẠT thì không đăng.

---

## 16. Lỗi thường gặp + cách xử lý

| Lỗi | Dấu hiệu | Xử lý |
|---|---|---|
| **Voice Studio health FAIL** | GET /health không trả về "ok" hoặc models_ready không phải true | Cài/khởi động lại Voice Studio TRONG conversation đó rồi kiểm tra lại; không mở conversation mới để fix (mục 4.3) |
| **Giọng clone không có trên VM mới** | Chỉ có profile demo (giọng tiếng Anh), không có giọng đã clone | Nạp lại giọng từ backup trên Drive (mục 4.4); kiểm chứng bằng câu thử tiếng Việt; lưu backup nếu chưa có |
| **Antigravity không thấy file** | Báo không tìm thấy clip / kịch bản | Kiểm tra file đã upload lên Drive chưa (mục 5.2), đúng folder slot chưa, Antigravity đã import đúng folder gốc chưa (mục 2.2). Không gửi file qua URL. |
| **Antigravity báo lỗi render** | Render thất bại, báo lỗi kỹ thuật | Mô tả đúng lỗi cho Antigravity và bảo nó tự sửa (mục 14.2); tính vào 2 lượt fix |
| **Text thiếu Stroke hoặc Shadow** | Chữ không có Stroke đen hoặc không có Shadow đen | QC FAIL — gửi Antigravity fix (1 lượt); kiểm tra lại toàn bộ chữ trên bản mới |
| **LUT sai cường độ / áp 2 lần** | Màu sai, da bị ám màu, sản phẩm đổi màu | QC FAIL — gửi Antigravity fix (áp LUT đúng 35%, 1 lần, trước text) |
| **Audio có nhạc / SFX / hai giọng chồng** | Nghe thấy nhạc nền, sound effect, hoặc 2 giọng cùng lúc | QC FAIL — gửi Antigravity fix (mute tất cả audio nguồn, chỉ track Voice Studio) |
| **A/V không đồng bộ** | Câu thoại không khớp hình ảnh tại đúng giây | QC FAIL — gửi Antigravity fix (chỉnh timeline theo voice thực tế, dùng B-roll nếu lệch khẩu hình) |
| **Sai SKU / sai nhân vật** | Sản phẩm trong final sai mẫu/màu; mặt nhân vật khác ảnh neo | QC FAIL — gửi Antigravity fix (kiểm tra lại source, đúng SKU/nhân vật) |
| **Hết 2 lượt fix vẫn lỗi** | Đã fix 2 lần, final vẫn lỗi | BÁO LỖI, giữ file/log, không đăng (mục 14.3) |
| **Conversation bị tràn context** | Antigravity quên/lẫn video (lấy nhầm kịch bản/clip) | Dừng conversation đó; tạo conversation MỚI cho video (không dùng chung conversation — mục 3); gửi lại lệnh đầy đủ |
| **Antigravity dùng skill v4.1 / prompt cũ** | Antigravity làm theo skill cũ, không theo prompt v2 | Dừng, nhắc lại: dùng Skill Editfortiktok + Remotion + Voice Studio + prompt v2 (mục 6); gửi lại lệnh đầy đủ |

---

## 17. Script kèm theo

### 17.1. `scripts/check-antigravity-command.py` — Kiểm tra lệnh dựng trước khi gửi
- **Dùng để:** kiểm tra lệnh dựng một-shot (file .md chứa lệnh) đã đủ thành phần và không có nội dung cấm không, trước khi gửi cho Antigravity.
- **Kiểm tra:** có prompt v2 nguyên văn không; có kịch bản tagged đã dán không (không phải bản thường — thiếu tagged là FAIL); có đường dẫn folder Drive không; có danh sách file thật (manifest) không; có Product Lock / góc video / lưu ý claim không; có giá chính xác không (chỉ cho dạng CHE); có từ tuyệt đối không ("cực kỳ", "số 1", "100%", "tốt nhất", "cam kết"); có nhắc tới skill Antigravity v4.1 / prompt cũ không (cấm); có lệnh "đăng TikTok" không (Antigravity không đăng); có dùng chung conversation cho nhiều video không (cấm — mỗi video 1 conversation riêng, mục 3); có dựng trước khi Voice Studio sẵn sàng không (cấm — cài Voice Studio trước, health OK rồi mới dựng, mục 4).
- **Cách dùng:** `python3 check-antigravity-command.py lenh-dung.md` (file .md chứa lệnh dựng đã lắp).
- **Kết quả:** PASS / FAIL + liệt kê từng lỗi (thiếu thành phần nào, nội dung cấm nào). FAIL thì sửa lệnh trước khi gửi — không gửi lệnh lỗi cho Antigravity (Antigravity làm theo lệnh lỗi thì video lỗi theo).

### 17.2. `scripts/verify-final.py` — Kiểm tra final.mp4 đúng chuẩn xuất
- **Dùng để:** kiểm tra final.mp4 (đã tải về máy) có đúng chuẩn xuất không (mục 11) trước khi Final-QC.
- **Kiểm tra:** MP4, H.264, 1080x1920, 30fps CFR, yuv420p, BT.709, bitrate video 12–18 Mbps (FAIL nếu ngoài khoảng — chỉ dùng bitrate của track video, không dùng bitrate tổng của file), AAC-LC 44.1kHz stereo, bitrate audio 192–200 kbps (dưới mục tiêu là NOTE, không phải FAIL — khi voice rõ và ASR đầy đủ; trên 200 kbps là NOTE khác — kiểm tra lại render), faststart (moov trước mdat), thời lượng 30–45s, kích thước file hợp lý (không 0, không > 128 MB — trên 128 MB là NOTE, cần bản đăng riêng nếu vượt giới hạn tải thực tế).
- **Cách dùng:** `python3 verify-final.py final.mp4` hoặc `python3 verify-final.py final.mp4 --decode` (thêm kiểm tra decode bằng ffmpeg -xerror).
- **Kết quả:** PASS / FAIL + NOTE (bitrate audio dưới mục tiêu) + liệt kê từng lỗi. FAIL thì gửi Antigravity fix (tính vào 2 lượt fix).
- **Script PASS KHÔNG có nghĩa là đạt QC đầy đủ:** script chỉ kiểm tra thông số kỹ thuật — script **không kiểm tra** LUFS, text preset (Stroke + Shadow), LUT, nhân vật cố định, đồng bộ giọng-hình. Các mục đó vẫn phải kiểm tra thủ công đủ 6 cổng Final-QC (mục 15). Script PASS chỉ có nghĩa là "đủ điều kiện chuyển sang Final-QC", không phải "ĐẠT — SẴN SÀNG ĐĂNG". (CFR thì script CÓ kiểm tra — đối chiếu avg fps với r_frame_rate.)
- **Bản script đã chốt:** đây là bản `verify-final.py` duy nhất dùng chung cho toàn bộ bộ plugin (đồng bộ với skill Quy trình sản xuất) — kiểm tra: faststart, CFR, yuv420p, BT.709, file ≤ 128 MB, cờ `--decode`, bitrate video 12–18 Mbps dạng FAIL; thông điệp có dấu tiếng Việt.
- **Yêu cầu:** máy đã cài `ffprobe` và `ffmpeg` (thuộc bộ ffmpeg).

### 17.3. Quy tắc dùng script
- Script là **công cụ hỗ trợ kiểm tra kỹ thuật**, không thay thế kiểm tra bằng mắt (xem/nghe final, kiểm tra chữ, LUT, đồng bộ A/V phải làm bằng mắt/tai).
- **Script PASS không có nghĩa là đạt QC đầy đủ** — xem mục 17.2: script chỉ kiểm tra thông số kỹ thuật, không kiểm tra LUFS / text preset (Stroke + Shadow) / LUT / nhân vật cố định / đồng bộ giọng-hình. Vẫn phải QC thủ công đủ 6 cổng Final-QC.
- Chạy `check-antigravity-command.py` cho **mọi lệnh dựng** trước khi gửi — không gửi lệnh chưa kiểm tra.
- Chạy `verify-final.py` cho **mọi final** trước khi Final-QC — không QC final chưa kiểm tra kỹ thuật.
- Nếu script báo PASS nhưng kiểm tra bằng mắt phát hiện lỗi (ví dụ: sai SKU, sai mặt, chữ thiếu Shadow) thì **kiểm tra bằng mắt thắng** — gửi Antigravity fix.

---

## 18. Cần lấy từ khách hàng lúc setup (không có sẵn trong skill)

Skill này không chứa thông tin tài khoản. Khi setup cho khách hàng mới, lấy các thông tin sau từ khách hàng (chỉ lấy, không ghi sẵn giá trị thật vào skill):

| Thông tin cần lấy | Dùng để làm gì |
|---|---|
| Tài khoản Google có gói Ultra | Để dùng Antigravity + Drive (cùng 1 tài khoản làm cả 2 việc — xem mục 2.1) |
| Project Antigravity (tên project) | Để tạo conversation dựng video và import folder Drive (xem mục 2.2) |
| Folder gốc trên Drive (tên folder + ID) | Để Antigravity lấy tài sản từ folder slot (xem mục 5) |
| Giọng đọc Voice Studio đã clone sẵn (tên giọng) | Để nạp lại giọng trong conversation mới (xem mục 4.4) |
| Nhân vật cố định của kênh (ảnh nhân vật) | Để Antigravity giữ đúng nhân vật trong video (xem mục 7.2) |
| Skill Editfortiktok + Remotion + Voice Studio (link/file cài) | Để cài vào Antigravity lúc setup (xem mục 1.3) |
| Quy tắc riêng của khách hàng (nếu có) | Ví dụ: preset text khác, LUT khác, chuẩn xuất khác — ghi đè lên quy tắc mặc định trong skill và ghi rõ đã ghi đè |

**Bảo mật:** không ghi mật khẩu, mã xác minh, hay thông tin đăng nhập vào skill hay bất kỳ file nào của bộ skill. Thông tin đăng nhập chỉ dùng lúc setup qua kênh bảo mật riêng, không lưu trong skill.

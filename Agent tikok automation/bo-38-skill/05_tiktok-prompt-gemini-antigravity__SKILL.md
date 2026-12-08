---
name: tiktok-prompt-gemini-antigravity
description: Bộ prompt Gemini + Antigravity (nguyên văn, đã khử thông tin tài khoản) cho TikTok Shop Affiliate — prompt v3 viết kịch bản ~40s (AIDA, hook mạnh, voice only) kèm guardrail giá che v4, prompt #2 gắn lệnh cảm xúc Voice Studio, prompt Antigravity v2 dựng video trong 1 lệnh duy nhất. Dùng khi viết kịch bản và dựng video cho một video đã chốt sản phẩm. File prompt đầy đủ: prompts.md trong cùng thư mục skill.
---

# PROMPT GEMINI + ANTIGRAVITY — TikTok Shop Affiliate

> **Skill này là nguồn duy nhất của toàn bộ prompt (nguyên văn) cho bước viết kịch bản + dựng video.**
> File prompt đầy đủ: **`prompts.md`** trong cùng thư mục skill — copy đúng khối lệnh trong từng bước, **không sửa chữ nào**.
> Skill này KHÔNG chứa bất kỳ thông tin tài khoản nào (không tên tài khoản TikTok, không email Google, không mật khẩu, không voice clone ID/tên giọng, không file nhân vật, không Drive folder ID/tên). Các giá trị thuộc về tài khoản được liệt kê ở mục 7 — lấy từ khách hàng lúc setup, không có sẵn trong skill.
> Chỉ làm theo workflow mới nhất. Workflow cũ (viết kịch bản bằng ChatGPT, tạo video bằng Muse AI, skill Antigravity v4.1 / prompt 01:32) đã bị thay thế hoàn toàn — không dùng nữa.
> Nhất quán với skill `tiktok-viet-kich-ban` (đợt 1): prompt v3, guardrail giá che v4 và prompt #2 trong skill này **giống nguyên văn** prompt trong skill đó. Nếu hai nơi lệch nhau, lấy bản trong `prompts.md` của skill này làm chuẩn và báo lại để đồng bộ.

---

## 0. Mục đích và vị trí trong workflow

### 0.1. Skill này làm gì
Cung cấp toàn bộ câu lệnh (prompt) đã chốt để làm 1 video TikTok Shop Affiliate, từ viết kịch bản đến dựng video:

| Prompt | Dùng cho | Dán ở đâu | Đầu ra |
|---|---|---|---|
| **Prompt v3** (+ guardrail giá che v4 ở cuối) | Gemini viết kịch bản thường | Phiên chat Gemini mới, 1 phiên / 1 video | `script.md` (bản thường) → **Flow** làm clip |
| **Prompt #2** (+ bảng lệnh cảm xúc Voice Studio) | Gemini gắn lệnh cảm xúc vào kịch bản | CÙNG phiên chat Gemini, ngay sau khi có kịch bản thường | `script-tagged.md` (bản tagged) → **Antigravity / Voice Studio** đọc giọng |
| **Prompt Antigravity v2** | Antigravity dựng video | Conversation Antigravity MỚI, 1 conversation / 1 video, sau khi Voice Studio health OK | `final.mp4` → Final-QC → đăng |

### 0.2. Luồng 1 video — tóm tắt
```
1. Gemini (prompt v3 + guardrail)  →  script.md (bản thường)
2. Gemini (prompt #2)              →  script-tagged.md (bản tagged)
3. Flow dùng script.md             →  clip Flow (flow-canh-C1.mp4 ...)
4. Tìm clip trám + đưa toàn bộ source lên Drive folder slot
5. Antigravity (conversation mới → cài Voice Studio → health OK → 1 lệnh prompt v2 + script-tagged.md)
                                   →  final.mp4
6. Final-QC → fix nếu cần (tối đa 2 lượt) → đăng
```

### 0.3. Hai bản kịch bản — KHÔNG BAO GIỜ trộn
| File | Nội dung | Dùng cho | Cấm |
|---|---|---|---|
| **`script.md`** | Kịch bản **thường** (voice thuần, không lệnh cảm xúc) | **Flow** làm clip | Không gửi cho Antigravity |
| **`script-tagged.md`** | Kịch bản **đã gắn lệnh cảm xúc** Voice Studio | **Antigravity / Voice Studio** đọc giọng mới | Không gửi cho Flow |

Hai bản khác nhau, không được trộn, không gửi nhầm. Flow chỉ nhận bản thường; Antigravity chỉ nhận bản tagged.

---

## 1. Prompt v3 — Gemini viết kịch bản thường

### 1.1. Chuẩn bị (trước khi dán prompt)
1. Mở **phiên chat Gemini MỚI** cho video này — một phiên / một video, không dùng chung phiên cho nhiều sản phẩm.
2. Dùng model **"Hydrogen High"** (tên đầy đủ có thể hiển thị là "Gemini 4 Hydrogen High" — thấy tên đó thì chọn luôn, không dừng hỏi). **Kiểm chứng tên model lúc chạy** — tên model có thể đổi; nếu không thấy đúng tên thì dừng lại hỏi khách, không tự chọn model khác.
3. Gửi **ảnh sản phẩm + thông tin sản phẩm đã xác minh** vào phiên chat (tên, giá live, rating, shop, hoa hồng, tính năng — chỉ tính năng PDP đã xác minh, không thêm tính năng chưa xác minh).
4. **Không gửi thêm yêu cầu nào khác** ngoài prompt v3 — không thêm giới hạn, không thêm ví dụ, không thêm hướng dẫn riêng. Prompt v3 đã đủ.

### 1.2. Prompt v3 (NGUYÊN VĂN, không sửa chữ nào — đã gồm guardrail giá ở cuối)
Xem `prompts.md` — Phần 1, Bước 2. Copy đúng khối lệnh trong đó.

### 1.3. Giải thích từng phần của prompt v3 (để hiểu, không để sửa)
| Phần prompt | Ý nghĩa |
|---|---|
| "dùng skill @humanizer" | Viết theo kỹ thuật viết tự nhiên — ngôn ngữ như người thật nói, không như quảng cáo. "@humanizer" là skill/kỹ thuật viết tự nhiên trong môi trường Gemini của khách gốc. Nếu môi trường Gemini của bạn không có skill tên "@humanizer": **giữ nguyên prompt (đừng tự bịa skill thay thế)** — phần còn lại của prompt đã đủ để Gemini hiểu. |
| "kịch bản tầm 40s" | Độ dài voice ~40 giây (30–45s chấp nhận được). |
| "theo phương pháp AIDA" | Cấu trúc: Attention (hook) → Interest → Desire → Action (kêu gọi hành động). |
| "ngôn ngữ phải tự nhiên (tránh tạo cảm giác mình đang bán hàng lùa khách)" | Giọng văn như chia sẻ thật, không như rao bán. Người xem không được cảm thấy bị "lùa". |
| "thực tế đánh trúng nỗi đau khách hàng" | Nêu đúng vấn đề thật mà khách hàng đang gặp — không nêu vấn đề bịa. Chỉ dùng tính năng đã xác minh trên PDP. |
| "hook thật mạnh... (hành động bất ngờ, hay giật gân, la hét...)" | 3 giây đầu phải giữ chân người xem bằng hành động bất ngờ / giật gân / la hét. Hook mạnh vẫn phải tuân thủ chống vi phạm (mục 5). |
| "Viết nguyên voice thôi nhưng voice, ko cần những thứ rườm rà khác" | **Chỉ viết lời thoại (voice)** — không viết hướng dẫn cảnh quay, không viết "Cảnh 1:", không viết ghi chú nhạc, không viết chữ hiện trên màn hình, không viết phần mở đầu/kết luận thừa. |
| Đoạn guardrail giá (đoạn 2 của prompt) | Quy tắc giá che v4 — xem chi tiết mục 2. |

### 1.4. Sau khi Gemini viết xong
- Chờ Gemini viết xong kịch bản thường trong cùng phiên chat. Không ngắt giữa chừng, không gửi thêm yêu cầu khi Gemini đang viết.
- Kiểm tra ngay: chỉ tính năng PDP đã xác minh, không từ tuyệt đối, giá (nếu có) đúng dạng che (mục 2), hook mạnh nhưng không vi phạm (mục 5).
- Nếu đạt thì lưu thành **`script.md`** (bản thường — bản này cho **Flow**). Nếu thiếu/sai thì yêu cầu Gemini sửa trong cùng phiên chat (tối đa 2 lần).
- **Không ép số từ, không cấm từ cụ thể** — để Gemini viết tự do theo prompt (trừ các cấm ở mục 5).

---

## 2. Guardrail giá che v4 — đi kèm prompt v3

Guardrail này **nằm trong prompt v3** (đoạn 2, xem `prompts.md` — Phần 1, Bước 2). Gemini chỉ được nhắc giá ở **dạng CHE (masked)**:

| Giá live | Dạng CHE được phép nói | Ví dụ |
|---|---|---|
| 70.000–99.000₫ | Chỉ nói **'vài chục nghìn' / 'mấy chục nghìn'** — **không con số nào** | Giá 89.000₫ → "chỉ vài chục nghìn" |
| Giá khác (ngoài 70–99k₫) | **Chữ số đầu + 'x' / 'xx'** | 178.000₫ → 'chỉ 1xx cá'; 56.000₫ → '5x cá'; 234.000₫ → '2xx cá' |

**TUYỆT ĐỐI KHÔNG:**
- Không bao giờ viết **giá chính xác** (không con số thật nào của giá).
- Không 'chỉ còn hơn / chỉ hơn / còn hơn + số'.
- Không 'chưa đến XXX cá' với XXX cụ thể.
- Quy tắc này áp dụng cho **cả voice VÀ caption/chữ trên màn hình**.

**Kiểm tra lại sau khi viết:** guardrail trong prompt không đảm bảo Gemini tuân theo 100% — người kiểm tra vẫn phải tự kiểm tra lại giá trong kịch bản trước khi lưu. Nếu giá live đã đổi và dạng che cũ không còn bao phủ giá live mới, **bỏ hẳn câu nhắc giá** khỏi kịch bản, không sửa dạng che cho khớp giá mới bằng cách bịa số.

---

## 3. Prompt #2 — Gemini gắn lệnh cảm xúc Voice Studio

### 3.1. Khi nào dán prompt #2
- **Ngay sau khi có kịch bản thường**, trong **CÙNG phiên chat** với Gemini (không mở phiên mới).
- Gửi kèm **bộ lệnh cảm xúc Voice Studio** (bảng ở mục 3.3) rồi dán prompt #2 — để Gemini biết dùng lệnh nào.

### 3.2. Prompt #2 (NGUYÊN VĂN, không sửa chữ nào)
Xem `prompts.md` — Phần 1, Bước 4. Copy đúng khối lệnh trong đó.

### 3.3. Bộ lệnh cảm xúc Voice Studio (gửi kèm prompt #2)

| Lệnh | Tác dụng | Cách dùng đúng |
|---|---|---|
| `[pause]` | Ngắt nghỉ ngắn | Đặt giữa 2 câu hoặc giữa 2 ý |
| `[pause 500ms]` | Ngắt nghỉ đúng 500ms | Khi cần ngắt đúng nhịp ngắn |
| `[pause 1.5s]` | Ngắt nghỉ 1,5 giây | Khi cần ngắt dài tạo hồi hộp (ví dụ: trước khi tiết lộ) |
| `[emphasis]...[/emphasis]` | Nhấn mạnh một cụm | Gắn thẻ cho **CẢ CỤM**, không gắn 1 từ lẻ. Ví dụ: `[emphasis]không tốn một xu[/emphasis]` |
| `[slow]...[/slow]` | Đọc chậm một đoạn | Đoạn cần nhấn nhá, lắng đọng (ví dụ: nêu nỗi đau) |
| `[fast]...[/fast]` | Đọc nhanh một đoạn | Đoạn hào hứng, dồn dập (ví dụ: liệt kê tính năng nhanh) |
| `[laughter]` | Cười | Sau câu hài hước |
| `[sigh]` | Thở dài | Sau câu nêu nỗi đau / mệt mỏi |
| Dấu `...` | Ngắt nghỉ hồi hộp | Cuối câu lửng, tạo tò mò |
| Dấu `!` | Tăng năng lượng | Cuối câu hét, câu cảm thán |
| Xuống dòng | Lấy hơi | Ngắt đoạn = khoảng thở tự nhiên |

**Mật độ tag: 3–8 tag / 110 từ.** Quá ít thì giọng đọc phẳng, không nhấn nhá; quá nhiều thì giọng đọc giật cục, mất tự nhiên. Đếm tag trong `script-tagged.md` sau khi Gemini gắn xong — nếu ngoài khoảng 3–8/110 từ thì yêu cầu Gemini điều chỉnh trong cùng phiên chat (tối đa 2 lần).

### 3.4. CẤM — những tag KHÔNG BAO GIỜ dùng
| Loại tag cấm | Ví dụ | Vì sao cấm |
|---|---|---|
| Tag kiểu ElevenLabs | `[excited]`, `[whispers]`, `[happy]`, ... | Voice Studio sẽ **ĐỌC TO** các tag này thành lời, hỏng audio |
| Tag SSML XML | `<emphasis>`, `<break>`, ... | Chưa xác minh, có thể bị đọc to |

Chỉ dùng đúng các lệnh trong bảng mục 3.3. Nếu Gemini tự thêm tag lạ, yêu cầu gỡ bỏ và gắn lại bằng đúng bảng lệnh.

### 3.5. Lưu bản tagged
Lưu bản đã gắn lệnh cảm xúc thành **`script-tagged.md`** (bản tagged — bản này cho **Antigravity**). Kiểm tra: nội dung lời thoại phải giống hệt `script.md` (chỉ thêm tag, không đổi câu chữ, không đổi giá che).

---

## 4. Prompt Antigravity v2 — dựng video trong 1 lệnh duy nhất

### 4.1. Chuẩn bị (trước khi gửi lệnh dựng)
1. Mở conversation Antigravity **MỚI** cho video này. **Mỗi video một conversation riêng** — không dùng chung một conversation cho nhiều video (sẽ tràn context, agent quên/lẫn video).
2. **Cài Voice Studio TRƯỚC TIÊN** trong conversation mới, rồi kiểm tra health:
   - GET `http://localhost:3900/health` phải trả về `status: "ok"`.
   - GET `http://localhost:3900/setup/status` phải có `models_ready: true`.
   - **Chỉ khi health OK mới gửi lệnh dựng.** KHÔNG dựng khi Voice Studio chưa sẵn sàng.
   - Nếu health FAIL: cài/khởi động lại Voice Studio TRONG conversation đó rồi kiểm tra lại; không mở conversation mới để "fix" khi health fail.
   - Voice Studio chỉ chạy trong một conversation — không cài song song ở conversation khác.
3. Chuẩn bị source: đưa **toàn bộ source** lên folder slot trên Drive của video (clip Flow + clip trám, phải là **file thật**). Antigravity **không tự tải clip qua URL** được (trình duyệt của nó không đăng nhập Google, lỗi 403).
4. Voice clone: dùng voice đã clone sẵn **của kênh đó** [lấy từ khách ở bước setup], không clone lại cho từng video. **Không dùng nhầm voice của kênh khác.**

### 4.2. Gửi MỘT LỆNH DUY NHẤT (nguyên văn, không sửa chữ nào)
Gửi toàn bộ source + kịch bản **TAGGED** (`script-tagged.md`) + prompt v2 trong **MỘT LỆNH DUY NHẤT**. Xem `prompts.md` — Phần 2, Bước 4. Copy đúng khối lệnh trong đó.

Lệnh này yêu cầu Antigravity: dùng Skill Editfortiktok để edit toàn bộ video từ kịch bản và source; dùng Remotion để dựng video và Skill Voice Studio để tạo giọng đọc mới theo kịch bản (có nhấn nhá, ngắt nghỉ, tốc độ phù hợp với hình ảnh); tắt hoàn toàn âm thanh gốc của Flow và footage thật; tuân thủ tuyệt đối preset text căn giữa, Stroke đen, Shadow đen, LUT Action 5 cường độ 35% và thông số xuất video trong Skill; thêm đầy đủ hiệu ứng chuyển cảnh, sound effect, cảnh trám; tự kiểm chứng toàn bộ video sau khi render; nếu phát hiện lỗi thì sửa lại trước khi bàn giao file `final.mp4`.

### 4.3. Sau khi dựng
- Antigravity dựng xong thì kiểm tra final, làm Final-QC, fix nếu lỗi (tối đa 2 lượt fix).
- Nếu Antigravity báo lỗi: mô tả đúng lỗi đó cho Antigravity và bảo nó tự sửa lỗi.

### 4.4. Lưu ý về model và skill
- **Không dùng skill Antigravity v4.1 cũ / prompt 01:32 nữa.** Dùng Skill Editfortiktok + prompt v2 ở mục 4.2.
- Model Antigravity là **"Neon High"** (tên đầy đủ có thể hiển thị là "Gemini 4 Neon High"). **Đừng nhầm với "Hydrogen High"** (đó là model Gemini viết kịch bản, không phải model Antigravity). Kiểm chứng tên model lúc chạy.
- Kịch bản gửi kèm Antigravity là bản **TAGGED** (`script-tagged.md`). Flow dùng bản **THƯỜNG** (`script.md`). Không gửi nhầm.

---

## 5. Chống vi phạm — áp dụng cho cả 3 prompt

Hook mạnh (bất ngờ / giật gân / la hét) vẫn phải tuân thủ luật chống vi phạm:
- On-screen product = đúng sản phẩm đã liên kết; chỉ nói tính năng đã xác minh trên PDP, đúng từng chữ.
- Không từ tuyệt đối ("cực kỳ", "số 1", "100%", "tốt nhất", "cam kết").
- Không sản phẩm trông như hàng giả; không vật nguy hiểm (dao/lưỡi dao/vật sắc nhọn/vũ khí/lửa, đặc biệt cận cảnh).
- Không mặt/giọng thật/trẻ em.
- Mỗi câu thoại phải mô tả đúng hình ảnh đang hiện trên màn hình tại đúng giây đó (đồng bộ giọng–hình).
- Một video = một giọng đọc tiếng Việt nhất quán, không chồng 2 giọng trong 1 video; chuẩn âm thanh −16 LUFS, true peak ≤ −1 dBTP.
- Nếu một yêu cầu trong prompt xung đột với luật chống vi phạm, luật chống vi phạm thắng — sửa kịch bản cho an toàn, không giữ câu vi phạm.

---

## 6. Các lỗi thường gặp

| Lỗi | Cách xử lý |
|---|---|
| Gemini viết giá chính xác trong kịch bản | Yêu cầu Gemini sửa trong cùng phiên chat (tối đa 2 lần). Nếu vẫn sai, tự sửa tay theo mục 2 rồi mới lưu. |
| Gemini thêm tag kiểu ElevenLabs / SSML vào kịch bản tagged | Yêu cầu gỡ bỏ, gắn lại chỉ bằng bảng lệnh mục 3.3. |
| Mật độ tag ngoài 3–8/110 từ | Yêu cầu Gemini điều chỉnh trong cùng phiên chat. |
| Gửi nhầm bản script (Flow nhận tagged / Antigravity nhận thường) | Dừng ngay, gửi lại đúng bản. Kiểm tra tên file trước khi gửi. |
| Antigravity dựng khi Voice Studio chưa health OK | Dừng, cài/khởi động lại Voice Studio trong conversation đó, kiểm tra lại health rồi mới gửi lệnh dựng. |
| Antigravity báo không tải được clip qua URL | Đưa toàn bộ source lên Drive folder slot dưới dạng file thật rồi gửi lại lệnh. |
| Model Gemini / Antigravity không đúng tên lúc chạy | Dừng lại, kiểm chứng tên model, không tự chọn model khác. |

---

## 7. Cần lấy từ khách hàng lúc setup (không có sẵn trong skill)

Skill này không chứa thông tin tài khoản. Khi setup cho khách hàng mới, lấy các thông tin sau từ khách hàng (chỉ lấy, không ghi sẵn giá trị thật vào skill):

| Thông tin cần lấy | Dùng để làm gì |
|---|---|
| Tài khoản Gemini (tài khoản Google có gói cao cấp) | Để viết kịch bản bằng Gemini, model "Hydrogen High" |
| Giọng đọc Voice Studio đã clone sẵn (voice clone ID + tên giọng) | Để Antigravity đọc giọng mới theo kịch bản tagged (không clone lại cho từng video) |
| Nhân vật cố định của kênh (ảnh nhân vật) | Để Flow làm clip đúng nhân vật (không đổi nhân vật theo video) |
| Tài khoản TikTok + Showcase | Để biết sản phẩm nào đã có trong Showcase (kịch bản viết cho sản phẩm chưa có trong Showcase thì không đăng được) |
| Folder Drive của kênh | Để đưa source (clip Flow + clip trám) lên folder slot của video cho Antigravity dùng |
| Quy tắc riêng của khách hàng (nếu có) | Ví dụ: mức giá che khác v4, từ cấm riêng, giọng điệu riêng — ghi đè lên quy tắc mặc định trong skill và ghi rõ đã ghi đè |

**Bảo mật:** không ghi mật khẩu, mã xác minh, hay thông tin đăng nhập vào skill hay bất kỳ file nào của bộ skill. Thông tin đăng nhập chỉ dùng lúc setup qua kênh bảo mật riêng, không lưu trong skill.

---

## 8. Lịch sử phiên bản prompt (để đối chiếu, không để sửa)

- Prompt Gemini v3: chốt 06/12/2026 03:49 — AIDA ~40s, hook mạnh, voice only, kèm guardrail giá che v4.
- Prompt #2 (gắn lệnh cảm xúc Voice Studio): chốt 06/12/2026 03:50.
- Prompt Antigravity v2: chốt 05/12/2026 20:20 — 1 lệnh duy nhất, Skill Editfortiktok + Remotion + Voice Studio.
- Quy tắc giá che v4: chốt 06/12/2026 05:24.
- Quy tắc mỗi video một conversation Antigravity riêng: chốt 06/12/2026 17:04.
- Bản skill này (đợt 2, 08/12/2026): khử toàn bộ thông tin tài khoản khỏi file gốc, giữ nguyên văn toàn bộ prompt.

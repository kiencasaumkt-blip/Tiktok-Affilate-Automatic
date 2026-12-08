---
name: tiktok-viet-kich-ban
description: Viết kịch bản video TikTok Shop Affiliate bằng Gemini — prompt v3 (AIDA ~40s, hook mạnh, voice only) + prompt #2 (gắn lệnh cảm xúc Voice Studio), guardrail giá che v4, chống vi phạm và đồng bộ giọng–hình. Dùng khi viết kịch bản cho một video đã chốt sản phẩm, trước bước Flow làm clip. Đầu ra: script.md (bản thường, cho Flow) + script-tagged.md (bản đã gắn lệnh, cho Antigravity/Voice Studio).
---

# VIẾT KỊCH BẢN — TikTok Shop Affiliate

> **Skill này là Bước 2 trong Quy trình sản xuất (làm video).**
> Chỉ làm theo workflow mới nhất. Workflow cũ (viết kịch bản bằng ChatGPT, prompt cũ 05/12 04:55 không hook mạnh, không guardrail giá) đã bị thay thế hoàn toàn — không dùng nữa.
> Skill này KHÔNG chứa bất kỳ thông tin tài khoản nào của khách hàng (không tên tài khoản TikTok, không email Google, không mật khẩu, không voice clone, không nhân vật, không Drive). Các giá trị thuộc về tài khoản được liệt kê ở mục 16 — lấy từ khách hàng lúc setup, không có sẵn trong skill.

---

## 0. Mục đích và vị trí trong workflow

### 0.1. Bước này làm gì
Viết kịch bản voice (~40 giây) cho một video đã chốt sản phẩm, sao cho kịch bản vừa bán được hàng, vừa an toàn cho tài khoản, vừa khớp đúng hình ảnh sẽ quay. Kịch bản là xương sống của cả video — Flow làm clip theo kịch bản, Voice Studio đọc lại giọng theo kịch bản, Antigravity dựng video theo kịch bản. **Kịch bản sai thì mọi bước sau đều sai theo.**

### 0.2. Khi nào chạy bước này
- Sau khi **Bước 1 (Chọn sản phẩm)** đã chốt sản phẩm + góc video cho slot đó (xem skill Chọn sản phẩm).
- Mỗi video làm **một lần viết kịch bản riêng**, trong **một phiên chat Gemini riêng** — không dùng chung phiên cho nhiều sản phẩm, không dùng chung kịch bản cho nhiều video.

### 0.3. Đầu vào của bước này (phải có đủ mới viết)
| Đầu vào | Lấy ở đâu | Ghi chú |
|---|---|---|
| Sản phẩm đã chốt (tên, Product ID, SKU hero) | Bảng chốt Bước 1 | SKU hero = đúng mẫu/màu/biến thể sẽ quay |
| Ảnh hero sản phẩm | File ảnh hero của slot | Ảnh rõ, đúng SKU hero |
| Thông tin sản phẩm đã xác minh (PDP) | File PDP của slot | Tên, giá live, rating, shop, hoa hồng, tính năng — **chỉ tính năng PDP đã xác minh** |
| Góc video (bắt buộc, khác góc cũ) | Bảng chốt Bước 1 | Góc mới, khác hẳn các góc đã làm trước đó cho cùng sản phẩm |
| Danh sách góc cũ KHÔNG dùng lại | Lịch sử video của kênh | Liệt kê rõ để Gemini không viết trùng góc |
| Lưu ý claim riêng của sản phẩm | File brief của slot | Ví dụ: SKU nào là hero, tính năng nào KHÔNG được nói, từ nào KHÔNG được dùng |

### 0.4. Đầu ra của bước này (bàn giao cho bước Flow + Antigravity)
| File | Nội dung | Dùng cho |
|---|---|---|
| **`script.md`** | Kịch bản **thường** (voice thuần, không lệnh cảm xúc) | **Flow** làm clip |
| **`script-tagged.md`** | Kịch bản **đã gắn lệnh cảm xúc** Voice Studio | **Antigravity / Voice Studio** đọc giọng mới |

**Hai bản khác nhau, không được trộn, không gửi nhầm.** Flow chỉ nhận bản thường; Antigravity chỉ nhận bản tagged.

### 0.5. Quy tắc làm việc của bước này
- **Một phiên chat / một video** — không dùng chung phiên cho nhiều sản phẩm (sẽ lẫn context, Gemini viết nhầm sản phẩm).
- **Không ép số từ, không cấm từ cụ thể** — để Gemini viết tự do theo prompt (trừ các cấm ở mục 9).
- **Một video = một giọng đọc tiếng Việt nhất quán** — xem mục 3.6 (không chồng 2 giọng trong 1 video, chuẩn âm thanh −16 LUFS / true peak ≤ −1 dBTP).
- **Không tự đăng nhập bằng mật khẩu** — nếu phiên Gemini hết hạn thì báo lại, không tự xử lý đăng nhập.
- Kịch bản viết xong phải **kiểm tra** (mục 11) trước khi bàn giao — tối đa 2 lần yêu cầu Gemini sửa trong cùng phiên chat.
- **Không viết kịch bản khi chưa đủ điều kiện** — xem mục 13 (trường hợp BLOCKED).

---

## 1. Quy trình 5 bước — tóm tắt

```
Bước 1: Chuẩn bị — gửi ảnh hero + thông tin sản phẩm đã xác minh vào phiên chat Gemini MỚI
Bước 2: Dán prompt v3 (nguyên văn, mục 2) — Gemini viết kịch bản thường
Bước 3: Lưu kịch bản thường → script.md (bản này cho Flow)
Bước 4: Dán prompt #2 (nguyên văn, mục 3) trong CÙNG phiên chat — Gemini gắn lệnh cảm xúc
Bước 5: Lưu kịch bản đã gắn lệnh → script-tagged.md (bản này cho Antigravity)
```

Chi tiết từng bước ở mục 2–5. Sau bước 5, kiểm tra cả 2 bản theo mục 11 rồi mới bàn giao.

---

## 2. Bước 1 + 2 — Chuẩn bị và prompt v3 (viết kịch bản thường)

### 2.1. Bước 1 — Chuẩn bị
1. Mở **phiên chat Gemini MỚI** cho video này (một phiên / một video).
2. Dùng model **"Hydrogen High"** (tên đầy đủ có thể hiển thị là "Gemini 4 Hydrogen High" — thấy tên đó thì chọn luôn, không dừng hỏi).
3. Gửi **ảnh hero + thông tin sản phẩm đã xác minh** vào phiên chat (tên, giá live, rating, shop, hoa hồng, tính năng PDP — xem mẫu brief ở mục 12).
4. **Không gửi thêm yêu cầu nào khác** ngoài prompt v3 — không thêm giới hạn, không thêm ví dụ, không thêm hướng dẫn riêng. Prompt v3 đã đủ.

### 2.2. Bước 2 — Dán prompt v3 (NGUYÊN VĂN, không sửa chữ nào)

> **Bản nguyên văn đầy đủ** của prompt v3 (kèm guardrail giá) xem skill Prompt Gemini & Antigravity — file `prompts.md` (bản chuẩn dùng chung cho cả bộ plugin; đoạn dưới đây là cùng một nội dung).

```
Hình ảnh sp và thông tin sản phẩm đã gửi. Dựa vào thông tin sản phẩm, hãy dùng skill @humanizer viết cho tôi kịch bản tầm 40s theo phương pháp AIDA, ngôn ngữ phải tự nhiên (tránh tạo cảm giác mình đang bán hàng lùa khách) và thực tế đánh trúng nỗi đau khách hàng. Kịch bản phải có hook thật mạnh để thu hút người xem nhé. (kiểu những hành động bất ngờ, hay giật gân, la hét,....) Viết nguyên voice thôi nhưng voice, ko cần những thứ rườm rà khác.

Nếu kịch bản nhắc đến giá, CHỈ dùng dạng CHE (masked): giá 70.000–99.000₫ nói 'vài chục nghìn' / 'mấy chục nghìn' (không con số); giá khác dùng chữ số đầu + 'x'/'xx' — ví dụ 178.000₫ → 'chỉ 1xx cá', 56.000₫ → '5x cá', 234.000₫ → '2xx cá'. TUYỆT ĐỐI KHÔNG viết giá chính xác, không 'chỉ còn hơn/chỉ hơn/còn hơn + số', không 'chưa đến XXX cá' với XXX cụ thể.
```

### 2.3. Giải thích từng phần của prompt v3 (để hiểu, không để sửa)
| Phần prompt | Ý nghĩa |
|---|---|
| "dùng skill @humanizer" | Viết theo kỹ thuật viết tự nhiên — ngôn ngữ như người thật nói, không như quảng cáo. "@humanizer" là skill/kỹ thuật viết tự nhiên trong môi trường Gemini. Nếu môi trường Gemini không có skill tên "@humanizer": **giữ nguyên prompt (đừng tự bịa skill thay thế)** — phần còn lại của prompt đã đủ để Gemini hiểu. |
| "kịch bản tầm 40s" | Độ dài voice ~40 giây (30–45s chấp nhận được — xem mục 7). |
| "theo phương pháp AIDA" | Cấu trúc: Attention (hook) → Interest → Desire → Action (kêu gọi hành động) — xem mục 5. |
| "ngôn ngữ phải tự nhiên (tránh tạo cảm giác mình đang bán hàng lùa khách)" | Giọng văn như chia sẻ thật, không như rao bán. Người xem không được cảm thấy bị "lùa". |
| "thực tế đánh trúng nỗi đau khách hàng" | Nêu đúng vấn đề thật mà khách hàng đang gặp (phòng khô hanh, tủ lạnh lẫn mùi, chăn màn cồng kềnh...) — không nêu vấn đề bịa. |
| "hook thật mạnh... (hành động bất ngờ, hay giật gân, la hét...)" | 3 giây đầu phải giữ chân người xem bằng hành động bất ngờ / giật gân / la hét — xem mục 5.2. Hook mạnh vẫn phải tuân thủ chống vi phạm (mục 9). |
| "Viết nguyên voice thôi nhưng voice, ko cần những thứ rườm rà khác" | **Chỉ viết lời thoại (voice)** — không viết hướng dẫn cảnh quay, không viết "Cảnh 1:", không viết ghi chú nhạc, không viết chữ hiện trên màn hình, không viết phần mở đầu/kết luận thừa. |
| Đoạn guardrail giá (đoạn 2) | Quy tắc giá che v4 — xem chi tiết mục 6. |

### 2.4. Chờ Gemini viết xong — rồi làm gì
- Chờ Gemini viết xong kịch bản thường trong cùng phiên chat.
- **Không ngắt giữa chừng, không gửi thêm yêu cầu** khi Gemini đang viết.
- Khi Gemini viết xong, **kiểm tra ngay** theo mục 11.1 (kiểm tra kịch bản thường). Nếu đạt thì lưu; nếu thiếu/sai thì yêu cầu Gemini sửa trong cùng phiên chat (tối đa 2 lần — xem mục 11.3).

---

## 3. Bước 4 — Prompt #2 (gắn lệnh cảm xúc Voice Studio)

### 3.1. Khi nào dán prompt #2
- **Ngay sau khi có kịch bản thường**, trong **CÙNG phiên chat** với Gemini (không mở phiên mới).
- Gửi kèm **bộ lệnh cảm xúc Voice Studio** (bảng ở mục 3.3) rồi dán prompt #2 — để Gemini biết dùng lệnh nào.

### 3.2. Prompt #2 (NGUYÊN VĂN, không sửa chữ nào)

> **Bản nguyên văn đầy đủ** của prompt #2 xem skill Prompt Gemini & Antigravity — file `prompts.md` (bản chuẩn dùng chung cho cả bộ plugin; đoạn dưới đây là cùng một nội dung).

```
Đây là bộ lệnh cảm xúc của voice studio. Hãy xem xét và thêm những câu lệnh cảm xúc này vào kịch bản cho tôi sao cho lôi cuốn và giật gân và có độ hook mạnh.
```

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

### 3.4. CẤM — những tag KHÔNG BAO GIỜ dùng
| Loại tag cấm | Ví dụ | Vì sao cấm |
|---|---|---|
| **Tag kiểu ElevenLabs** | `[excited]`, `[whispers]`, `[happy]`, `[sad]`, `[angry]`... | Voice Studio sẽ **ĐỌC TO các tag này thành lời** (đọc luôn chữ "excited" ra tiếng), hỏng audio. |
| **Tag SSML XML** | `<emphasis>`, `<break>`, `<prosody>`... | Chưa xác minh, có thể bị đọc to thành lời. **Không dùng.** |

- Nếu Gemini tự thêm tag ElevenLabs hoặc SSML vào kịch bản tagged thì **bắt Gemini sửa lại** (xem mục 11.3) — không tự sửa bằng tay rồi gửi đi (dễ sót).
- Script `scripts/check-tagged.py` tự động phát hiện tag cấm — xem mục 15.

### 3.5. Yêu cầu với kịch bản tagged
- **Giữ nguyên nội dung voice + số từ** của kịch bản thường — chỉ thêm lệnh cảm xúc, không thêm/bớt/sửa lời thoại.
- Lệnh cảm xúc phải **đúng cú pháp** trong bảng mục 3.3 (đủ thẻ đóng cho `[emphasis]`, `[slow]`, `[fast]`).
- **Không được thêm con số giá nào** vào kịch bản tagged (kể cả khi kịch bản thường không có giá — tagged cũng không được thêm giá).

### 3.6. Quy tắc giọng đọc — một giọng Việt nhất quán cho cả video
- **Một video = MỘT giọng đọc tiếng Việt nhất quán từ đầu tới cuối.** Giọng đọc là giọng đã clone sẵn của kênh (lấy từ khách hàng lúc setup — xem mục 16), dùng cho mọi câu voice trong video. Không đổi giọng giữa chừng, không dùng 2 giọng khác nhau trong cùng 1 video.
- **Không chồng 2 giọng trong 1 video (never stack two voices):** không đọc đè 2 giọng lên nhau, không lồng thêm giọng thứ 2 làm nền/bè — mọi câu voice trong video chỉ có đúng 1 giọng đọc.
- **Chuẩn âm thanh giọng đọc:** normalize **−16 LUFS**, true peak **≤ −1 dBTP**. Giọng đọc do Voice Studio tạo ở bước Antigravity phải đạt chuẩn này trước khi dựng final (kiểm tra lại ở bước Final-QC nếu cần).
- **Giọng đọc phải khớp nhân vật cố định của kênh** (nhân vật nữ → giọng nữ, nhân vật nam → giọng nam) — lấy đúng giọng đã clone của kênh lúc setup, không dùng giọng của kênh khác.

---

## 4. Bước 3 + 5 — Lưu 2 bản kịch bản

### 4.1. Lưu kịch bản thường → `script.md`
- Sau khi Gemini viết xong kịch bản thường và kiểm tra đạt (mục 11.1), lưu thành file **`script.md`**.
- **Bản này cho Flow** — Flow dùng bản thường để làm clip (Flow không cần lệnh cảm xúc).
- Lưu vào folder slot của video (cả bản local staging và folder slot trên Drive — xem mục 14).

### 4.2. Lưu kịch bản tagged → `script-tagged.md`
- Sau khi Gemini gắn lệnh cảm xúc xong và kiểm tra đạt (mục 11.2), lưu thành file **`script-tagged.md`**.
- **Bản này cho Antigravity / Voice Studio** — Voice Studio đọc giọng mới theo bản tagged (có nhấn nhá, ngắt nghỉ, tốc độ).
- Lưu vào cùng folder slot với `script.md`.

### 4.3. Quy tắc không nhầm lẫn
- **Hai bản khác nhau, không được trộn, không gửi nhầm.**
- Flow dùng bản **THƯỜNG** (`script.md`). Antigravity dùng bản **TAGGED** (`script-tagged.md`).
- Trước khi gửi cho Flow/Antigravity, **mở file ra đọc lại tên file + nội dung đầu file** để xác nhận đúng bản.
- Nếu phát hiện đã gửi nhầm bản thì **dừng ngay, gửi lại đúng bản** — không để Flow/Antigravity làm tiếp với bản sai.

---

## 5. Cấu trúc kịch bản — AIDA + hook mạnh

### 5.1. Cấu trúc AIDA (~40 giây)

| Phần | Vai trò | Thời lượng gợi ý | Nội dung |
|---|---|---|---|
| **A — Attention (Hook)** | Giữ chân người xem trong 3 giây đầu | ~3–5s | Hành động bất ngờ / giật gân / la hét — xem mục 5.2 |
| **I — Interest** | Nêu nỗi đau thật của khách hàng | ~8–10s | Vấn đề khách đang gặp, nói đúng, nói thật, nói trúng |
| **D — Desire** | Cho thấy sản phẩm giải quyết nỗi đau đó | ~15–20s | Tính năng PDP (đúng từng chữ) + demo bằng hình ảnh — sản phẩm làm được gì, khác gì cách cũ |
| **A — Action (CTA)** | Kêu gọi hành động | ~3–5s | Bấm giỏ hàng góc trái, chọn mẫu sớm — ngắn gọn, không dài dòng |

### 5.2. Hook — 3 giây đầu quyết định tất cả
- **Hook phải mạnh:** hành động bất ngờ, giật gân, la hét — kiểu khiến người xem **dừng lướt** ngay.
- Ví dụ về dạng hook (không phải câu mẫu cố định — Gemini tự sáng tạo theo sản phẩm):
  - La hét / phản ứng mạnh: "Ê khoan! ...", "Trời ơi ...", "Đừng ...!"
  - Hành động bất ngờ: âm thanh đổ vỡ, đồ rơi, tình huống ngược đời.
  - Câu hỏi giật gân: chạm đúng nỗi đau mà người xem đang gặp ngay lúc đó.
- **Hook mạnh vẫn phải tuân thủ chống vi phạm** (mục 9):
  - Không vật nguy hiểm (không dao, không lửa, không đồ sắc nhọn trong hook).
  - Không mặt/giọng thật/trẻ em trong hook.
  - Không từ tuyệt đối trong hook.
  - Không claim sai sự thật để câu view (hook giật gân nhưng nội dung sau phải thật — không "treo đầu dê bán thịt chó").
- **Hook 3 giây** là một trong các tiêu chí chấm Win Index (trụ "Khả thi nội dung AI") — kịch bản không có hook mạnh thì video khó giữ view.

### 5.3. Nỗi đau khách hàng (Interest) — phải thật
- Nêu đúng vấn đề thật mà khách hàng đang gặp với sản phẩm/loại sản phẩm đó.
- Ví dụ: phòng bật điều hòa lâu, không khí khô hanh khó chịu → máy xông tạo ẩm; tủ lạnh bọc đồ ăn lẫn mùi → màng bọc kín; chăn màn dày cộm cất không gọn → hộp vải gấp gọn.
- **Không bịa nỗi đau** — nỗi đau phải là vấn đề thật, liên quan trực tiếp tới tính năng PDP của sản phẩm.
- Không nêu nỗi đau rồi không giải quyết (treo nỗi đau) — phần Desire phải cho thấy sản phẩm giải quyết đúng nỗi đau đó.

### 5.4. Desire — tính năng + demo
- Chỉ nói tính năng **có trong PDP, đúng từng chữ** (xem mục 9.1).
- Mỗi tính năng nêu ra phải **demo được bằng hình ảnh** trong video (Flow làm clip theo kịch bản — xem mục 10 về đồng bộ giọng–hình).
- Không liệt kê tính năng dài dòng như đọc catalogue — lồng tính năng vào tình huống, vào hành động.

### 5.5. CTA — ngắn gọn
- Kêu gọi hành động cuối video: bấm giỏ hàng góc trái, chọn mẫu sớm.
- **Ngắn gọn, 1–2 câu.** Không dài dòng, không lặp lại giá, không thêm cam kết.
- Không dùng từ tuyệt đối trong CTA ("tốt nhất", "rẻ nhất", "cam kết").
- Không nhắc giá trong CTA trừ khi dùng dạng CHE (mục 6) — và chỉ khi giá đã có trong kịch bản từ trước.

---

## 6. Guardrail giá — quy tắc giá che v4 (bắt buộc)

### 6.1. Quy tắc chung
- **Dạng CHE (masked) là dạng duy nhất được phép** nhắc giá trong kịch bản (voice), caption, và chữ trên màn hình.
- **TUYỆT ĐỐI KHÔNG viết giá chính xác** (không giá bán, không giá gốc).
- Guardrail giá trong prompt v3 (mục 2.2) đã gồm quy tắc này — Gemini phải tuân theo. Nhưng **người kiểm tra vẫn phải tự kiểm tra lại** (mục 11) vì Gemini có thể viết sai.

### 6.2. Bảng quy đổi dạng CHE

| Giá live | Dạng CHE được phép | Ví dụ |
|---|---|---|
| **70.000–99.000₫** | Chỉ nói **"vài chục nghìn"** / **"mấy chục nghìn"** — **KHÔNG con số** | Giá 98.010₫ → "Giá thì vài chục nghìn" |
| Giá khác (dưới 70k hoặc từ 100k trở lên) | **Chữ số đầu + "x" / "xx"** | 178.000₫ → "chỉ 1xx cá"; 56.000₫ → "5x cá"; 234.000₫ → "2xx cá" |
| Giá 39.000₫ | "3x cá" | 39.000₫ → "3x cá" |
| Giá 58.999₫ | "5x cá" | 58.999₫ → "5x cá" |

### 6.3. Cấm tuyệt đối
| Dạng cấm | Ví dụ | Vì sao cấm |
|---|---|---|
| Giá chính xác | "98.010 đồng", "178 nghìn", "199.949₫" | Lộ giá thật — vi phạm quy tắc giá che |
| Gợi ý cận dưới bằng số thật | "chỉ còn hơn 100 nghìn", "chỉ hơn 50 nghìn", "còn hơn 170 nghìn" | Gợi ý giá thật bằng số — vi phạm |
| "Chưa đến XXX cá" với XXX cụ thể | "chưa đến 200 cá", "chưa đến 100 cá" | Gợi ý giá thật bằng số — vi phạm |

### 6.4. Khi nào bỏ dòng giá
- Nếu giá live đổi khiến dạng CHE không còn đúng (ví dụ: giá live tăng từ 98k lên 120k thì "vài chục nghìn" không còn đúng) → **bỏ dòng giá khỏi kịch bản** (không sửa dạng CHE cho khớp giá mới bằng cách bịa).
- Nếu giá gốc cao nhất của SKU chưa xác minh được → **không nhắc giá** (không đoán giá gốc).
- Nếu không chắc dạng CHE có đúng không → **bỏ dòng giá** — thà không nhắc giá còn hơn nhắc sai.

### 6.5. Ghi chú lịch sử — biến thể nghiêm ngặt "không nhắc giá gì" (KHÔNG phải chuẩn hiện hành)
- **Đây chỉ là ghi chú lịch sử, KHÔNG phải quy tắc hiện hành.** Chuẩn hiện hành duy nhất là **giá che v4** ở mục 6.1–6.4: prompt v3 (mục 2.2) cho phép Gemini nhắc giá **chỉ bằng dạng CHE** — **dùng bản đó làm chuẩn**. Không tồn tại 2 chuẩn giá song song.
- Biến thể nghiêm ngặt này **chỉ xuất hiện trong đợt viết lại kịch bản ngày 06/12, trước khi giá che v4 được chốt**: brief lúc đó dùng guardrail nghiêm ngặt hơn — **không nhắc giá gì trong kịch bản** (không giá bán, không giá gốc, không "cá", không "nghìn").
- **Chỉ dùng biến thể này khi khách hàng yêu cầu riêng cho một video cụ thể** — và phải ghi rõ trong brief của video đó là đang dùng biến thể nghiêm ngặt theo yêu cầu riêng. Mọi video khác dùng chuẩn v4.
- Dù dùng bản nào, **người kiểm tra vẫn phải tự kiểm tra lại** (mục 11) — không tin hoàn toàn vào guardrail.
- Script `scripts/check-script.py` tự động phát hiện giá chính xác và dạng cấm — xem mục 15.

---

## 7. Độ dài kịch bản — ~40 giây

### 7.1. Quy tắc độ dài
- **Kịch bản tầm 40 giây.** Khoảng **30–45 giây chấp nhận được**.
- Độ dài tính bằng **thời gian đọc voice**, không tính bằng số từ (không ép số từ).
- Tham chiếu (không phải quy tắc cứng): tốc độ đọc tự nhiên, nhanh vừa phải là khoảng **2,5–3 từ/giây** (150–180 từ/phút) — kịch bản 40s tương đương khoảng **100–120 từ**. Chỉ dùng để ước lượng, không ép Gemini viết đúng số từ này.
- Người dùng thích **nhịp đọc nhanh, không thích đọc chậm** — kịch bản nên viết câu ngắn, dồn dập, không câu dài lê thê.

### 7.2. Khi kịch bản quá dài hoặc quá ngắn
- **Dài hơn 45s:** yêu cầu Gemini rút ngắn trong cùng phiên chat (cắt bớt câu thừa, không cắt hook, không cắt CTA).
- **Ngắn hơn 30s:** yêu cầu Gemini bổ sung trong cùng phiên chat (thêm 1 tình huống demo hoặc 1 tính năng PDP, không thêm lời sáo rỗng).
- **Tối đa 2 lần yêu cầu sửa** (xem mục 11.3). Sau 2 lần vẫn không đạt thì báo lại, không tự sửa tay rồi gửi đi (dễ sót lỗi khác).

---

## 8. Ngôn ngữ và giọng điệu

### 8.1. Nguyên tắc ngôn ngữ
- **Tự nhiên như người thật nói** — như đang chia sẻ với bạn bè, không như đang đọc quảng cáo.
- **Tránh tạo cảm giác "bán hàng lùa khách"** — không hối thúc, không dồn ép, không dùng giọng rao bán.
- **Thực tế** — nói đúng vấn đề thật, đúng tính năng thật, không phóng đại, không bịa.
- **Đánh trúng nỗi đau khách hàng** — nêu đúng vấn đề khách đang gặp (xem mục 5.3).

### 8.2. Nhịp điệu (dấu câu tạo nhịp — Voice Studio dùng dấu câu để ngắt nghỉ)
| Dấu câu | Tác dụng với Voice Studio |
|---|---|
| `...` | Ngắt nghỉ hồi hộp — cuối câu lửng, tạo tò mò |
| `!` | Tăng năng lượng — cuối câu hét, câu cảm thán |
| Xuống dòng | Lấy hơi — ngắt đoạn = khoảng thở tự nhiên |
| `,` | Ngắt ngắn trong câu |
| `?` | Giọng hỏi, lên giọng cuối câu |

- Viết câu ngắn, dùng dấu câu đúng nhịp — **dấu câu trong kịch bản thường cũng ảnh hưởng tới cách Voice Studio đọc** (kể cả khi chưa gắn lệnh cảm xúc).
- Không viết câu quá dài (trên 25 từ) — câu dài khó đọc tự nhiên, Voice Studio đọc sẽ đều đều, mất nhấn nhá.

### 8.3. Từ ngữ nên dùng / tránh dùng
| Nên dùng | Tránh dùng |
|---|---|
| Ngôn ngữ đời thường, gần gũi ("ê", "nè", "nha", "á") — đúng giọng Gen Z và giọng đời sống | Ngôn ngữ quảng cáo sáo rỗng ("sản phẩm tuyệt vời", "chất lượng hàng đầu") |
| Động từ hành động cụ thể (bọc, gấp, xếp, rót, quấn, cắm) | Tính từ chung chung không đo được ("rất tốt", "siêu xịn", "cực kỳ tiện") |
| Số liệu PDP cụ thể (450ml, 66L, 300 cái/túi, 20m) | Số liệu bịa hoặc làm tròn sai (nói "500ml" khi SKU hero là 300ml) |

---

## 9. Chống vi phạm trong kịch bản — kiểm tra ngay lúc viết

**Kiểm tra các điểm dưới đây NGAY LÚC VIẾT kịch bản, không đợi tới lúc quay hay QC. Kịch bản vi phạm bất kỳ điểm nào thì bắt Gemini sửa ngay (tối đa 2 lần), không bàn giao.**

### 9.1. Chỉ nói tính năng có trong PDP, đúng từng chữ
- Chỉ nói tính năng **có trong trang sản phẩm của shop (PDP)**, đúng từng chữ. Không bịa tính năng, không phóng đại tính năng.
- Nếu PDP không ghi rõ một tính năng thì **không được nói tính năng đó** — dù tính năng đó có vẻ hiển nhiên.
- **Ví dụ về lỗi claim (đã gặp thực tế):**
  - Máy xông tinh dầu: PDP ghi "tạo ẩm/dễ chịu" — **KHÔNG** claim chữa bệnh, khỏi khô da, khỏi ho.
  - Hộp vải: PDP ghi "chống thấm/chống bụi/chống ẩm/chống mốc" — **KHÔNG** phóng đại chịu lực vượt PDP.
  - Cốc sứ: PDP ghi "men bóng" — **KHÔNG** khẳng định men "không bong tróc" vượt PDP.
  - Đèn LED: PDP ghi "tiết kiệm tới 80% điện" — **KHÔNG** đưa claim này vào kịch bản (cờ từ Final-QC: claim tiết kiệm điện gây vi phạm). PDP ghi "cắt được" — **KHÔNG** demo cắt-nối dây trong video, **KHÔNG** nhắc cắt dây dưới bất kỳ hình thức nào (câu "cắt bớt cũng không hỏng" trong voice đã gây vi phạm).

### 9.2. Đúng SKU hero — không nhầm biến thể
- Kịch bản phải nói đúng **SKU hero** (mẫu/màu/biến thể sẽ quay), không nhầm sang SKU khác trong cùng listing.
- **Ví dụ về lỗi nhầm SKU (đã gặp thực tế):**
  - Máy xông: tiêu đề PDP ghi "500ML" nhưng SKU hero là **300ml** — kịch bản **KHÔNG** khẳng định hero 300ml có bình 500ml. Nêu cả hai loại 300ml/500ml, hoặc chỉ nói đúng dung tích theo SKU đang quay. Đúng SKU: trụ trắng; **KHÔNG** dùng biến thể hoa tulip.
  - Cốc sứ: hero SKU là **SKU A Ông già Noel + hộp quà (cốc ĐỎ)** — không dùng cốc xanh lá hay bộ 460ml + thìa (SKU khác).
  - Đèn LED: hero SKU là **20M Đa sắc (nhiều màu)** — ảnh warm-white chỉ là biến thể khác, không dùng làm hero.
  - Màng bọc: hero SKU là **túi màng bọc dạng rút treo tường, 300 cái/túi, tặng móc treo** — không tự thêm "kháng khuẩn, co giãn, dùng lại nhiều lần, chịu nhiệt" nếu PDP không ghi.

### 9.3. Không dùng từ tuyệt đối
- Cấm: **"cực kỳ", "số 1", "100%", "tốt nhất", "cam kết", "duy nhất", "hoàn hảo"** và các từ tuyệt đối tương tự.
- Nếu PDP của shop dùng từ tuyệt đối thì **vẫn không được dùng** — quy tắc này đứng trên PDP.
- Script `scripts/check-script.py` tự động phát hiện từ tuyệt đối — xem mục 15.

### 9.4. Không vật nguy hiểm, không mặt/giọng thật, không trẻ em
- **Không vật nguy hiểm** trong kịch bản: không dao, không lưỡi sắc, không vũ khí, không lửa — nhất là cận cảnh.
  - Ví dụ: màng bọc — **KHÔNG** quay dao/lưỡi cắt trong hook; trái cây/thịt chỉ hiện ở dạng **ĐÃ CẮT SẴN**, tay chỉ bọc màng. **KHÔNG** claim "tay không chạm trực tiếp vào cá" trừ khi PDP ghi công dụng vệ sinh tương đương.
  - Đèn LED — tay khô khi cắm điện, không quay cận ổ cắm hở.
- **Không mặt/giọng thật/trẻ em** trong kịch bản — nhân vật trong video là nhân vật cố định của kênh (không phải người thật), giọng đọc là Voice Studio (không phải giọng thật).
- **Không quay trẻ em** trong bất kỳ tình huống nào.

### 9.5. Không claim gây hiểu lầm
- Không claim "tay không chạm trực tiếp vào cá" trừ khi PDP ghi công dụng vệ sinh tương đương.
- Không claim men "không bong tróc" vượt PDP.
- Không claim tiết kiệm điện, không demo test IP65, không demo cắt-nối dây.
- Không khẳng định dung tích/kích thước sai SKU hero.
- Quy tắc chung: **nếu không chắc một claim có trong PDP không thì KHÔNG nói** — thà thiếu 1 câu còn hơn vi phạm 1 câu.

---

## 10. Đồng bộ giọng–hình (A/V sync) — viết kịch bản để hình khớp giọng

### 10.1. Nguyên tắc
- **Mỗi câu thoại phải mô tả đúng những gì đang diễn ra trên màn hình tại đúng giây đó.**
- Kịch bản không chỉ là lời thoại — kịch bản **quyết định hình ảnh**: Flow làm clip theo từng câu trong kịch bản (mỗi cảnh = một câu/ý trong kịch bản).
- Khi viết kịch bản, phải hình dung được **mỗi câu sẽ quay cái gì**: câu nào thì quay hành động nào, sản phẩm xuất hiện ra sao, nhân vật làm gì.

### 10.2. Cách viết để đồng bộ được
- **Một câu = một hành động / một hình ảnh.** Không viết 1 câu dài nói 3 việc khác nhau (Flow không biết quay cái nào trước).
- **Thứ tự câu = thứ tự hình ảnh.** Câu nào nói trước thì hình đó xuất hiện trước.
- **Tính năng nào nêu ra phải demo được bằng hình ảnh.** Nếu một tính năng không demo được bằng hình (chỉ nói suông) thì hoặc bỏ tính năng đó, hoặc đổi cách diễn đạt thành hành động quay được.
  - Ví dụ: thay vì nói "màng bọc co giãn tốt" (không quay được "co giãn"), hãy viết "rút màng vừa đĩa, bọc kín" (quay được hành động rút + bọc).
- **Không viết câu thoại mà hình ảnh không thể hiện được** (ví dụ: "giá rẻ lắm" mà hình không có giá — hoặc "mùi thơm lắm" mà hình không thể hiện mùi).

### 10.3. Kiểm tra đồng bộ (lúc QC, không phải lúc viết — nhưng viết phải tính trước)
- Sau khi video dựng xong, Final-QC sẽ kiểm tra đồng bộ bằng **ASR có timestamp đối chiếu với từng khung hình** (xem skill Final-QC).
- Nếu kịch bản viết không khớp hình (câu nói việc A mà hình quay việc B) thì QC sẽ FAIL và phải sửa — tốn 1 lượt fix trong tối đa 2 lượt.
- Vì vậy: **viết kịch bản đã phải tính trước hình ảnh**, không viết xong rồi mới lo hình.

---

## 11. Kiểm tra kịch bản — trước khi bàn giao

### 11.1. Kiểm tra kịch bản thường (`script.md`)
| Mục kiểm tra | Đạt khi... |
|---|---|
| Độ dài voice | ~40s (30–45s chấp nhận được) — ước lượng bằng số từ (mục 7.1) hoặc đọc thử |
| Cấu trúc AIDA | Có đủ 4 phần: Hook → Nỗi đau → Sản phẩm giải quyết → CTA |
| Chỉ voice | **Chỉ lời thoại** — không hướng dẫn cảnh quay, không "Cảnh 1:", không ghi chú nhạc, không chữ màn hình |
| Claim chỉ từ PDP | Mọi tính năng đều có trong PDP, đúng từng chữ (đối chiếu mục 9.1–9.2) |
| Không giá chính xác | Không có bất kỳ con số giá nào; giá (nếu có) chỉ dạng CHE (mục 6) |
| Không từ tuyệt đối | Không "cực kỳ", "số 1", "100%", "tốt nhất", "cam kết" (mục 9.3) |
| Không vật nguy hiểm | Không dao, không lửa, không đồ sắc nhọn (mục 9.4) |
| Không mặt/giọng thật/trẻ em | Không nhắc tới người thật, trẻ em |
| Góc đúng slot | Góc video khớp góc đã chốt ở Bước 1, khác góc cũ |
| Đúng SKU hero | Nói đúng mẫu/màu/biến thể hero, không nhầm SKU khác |

### 11.2. Kiểm tra kịch bản tagged (`script-tagged.md`)
| Mục kiểm tra | Đạt khi... |
|---|---|
| Giữ nguyên nội dung | Nội dung voice + số từ **giống hệt** kịch bản thường — chỉ thêm lệnh cảm xúc |
| Lệnh đúng cú pháp | Chỉ dùng lệnh trong bảng mục 3.3; thẻ đóng đủ cho `[emphasis]`, `[slow]`, `[fast]`; không lồng tag chéo sai thứ tự |
| Không tag cấm | Không tag ElevenLabs, không tag SSML (mục 3.4) |
| Không thêm giá | Không có con số giá nào được thêm vào (kể cả dạng CHE nếu bản thường không có) |
| Lệnh có ý nghĩa | Lệnh cảm xúc đặt đúng chỗ (nhấn mạnh ở câu quan trọng, ngắt nghỉ trước tiết lộ, cười sau câu hài) — không gắn lệnh bừa bãi |

### 11.3. Quy tắc sửa (tối đa 2 lần)
- Nếu kịch bản thiếu/sai thì **yêu cầu Gemini sửa trong cùng phiên chat** (không mở phiên mới).
- **Tối đa 2 lần yêu cầu sửa** cho mỗi bản (thường + tagged tính riêng).
- Khi yêu cầu sửa, **chỉ rõ lỗi cụ thể** (ví dụ: "câu X có giá chính xác 98.000, sửa thành dạng CHE 'vài chục nghìn'", "câu Y dùng từ 'tốt nhất', bỏ từ đó") — không nói chung chung "viết lại đi".
- Sau 2 lần vẫn không đạt thì **báo lại** (ghi rõ lỗi còn lại, dừng bước này) — không tự sửa tay rồi gửi đi (dễ sót lỗi khác, và làm mất tính nhất quán của kịch bản).

### 11.4. Script kiểm tra tự động
- Chạy `scripts/check-script.py` cho `script.md` và `scripts/check-tagged.py` cho `script-tagged.md` trước khi bàn giao (xem mục 15).
- Script chỉ phát hiện lỗi kỹ thuật (giá, từ tuyệt đối, tag cấm, độ dài ước lượng) — **không thay thế kiểm tra bằng mắt** ở mục 11.1–11.2 (claim PDP, đúng SKU, góc đúng slot phải kiểm tra bằng tay).

---

## 12. Mẫu brief — thông tin gửi Gemini cho mỗi video

### 12.1. Mẫu brief (dùng cho mọi video)

```
SẢN PHẨM: [Tên đầy đủ sản phẩm] ([Shop]), Product ID [ID].
Hero SKU: [mẫu/màu/biến thể chính xác sẽ quay — ví dụ: "Trụ trắng, SKU 300ml" / "Xanh Bi 66L" / "SKU A Ông già Noel + hộp quà (cốc ĐỎ)"].
GÓC VIDEO (bắt buộc, khác hẳn góc cũ): [TÊN GÓC — mô tả tình huống + demo cụ thể].
TÍNH NĂNG (chỉ từ PDP): [liệt kê tính năng PDP đã xác minh, đúng từng chữ].
Rating [X]★ ([N] đánh giá); đã bán [N]; tồn [N]. Hoa hồng [X]% — [N]₫/đơn. Giá live [N]₫ (thời điểm kiểm tra).
GÓC CŨ KHÔNG DÙNG LẠI: [liệt kê các góc đã làm trước đó cho cùng sản phẩm].
LƯU Ý CLAIM: [tính năng nào KHÔNG được nói / từ nào KHÔNG được dùng / SKU nào KHÔNG được nhầm].
```

### 12.2. Ví dụ brief 1 — Máy xông tinh dầu (góc: Phòng điều hòa khô hanh)

```
SẢN PHẨM: Máy Xông Tinh Dầu Phun Sương Tạo Ẩm (Shop Nga My), Product ID 1729428602809321825.
Hero SKU: Trụ trắng, SKU 300ml, mùi Sả Java.
  (Tiêu đề PDP ghi 500ML — kịch bản KHÔNG khẳng định hero 300ml có bình 500ml;
  nêu cả hai loại 300ml/500ml, hoặc chỉ nói đúng dung tích theo SKU đang quay.
  Đúng SKU: trụ trắng; KHÔNG dùng biến thể hoa tulip.)
GÓC VIDEO (bắt buộc, khác hẳn góc cũ): PHÒNG ĐIỀU HÒA KHÔ HANH — THÊM ẨM NHẸ, DỄ CHỊU.
  Phòng bật điều hòa lâu, không khí khô hanh khó chịu — nhân vật đặt máy xông cạnh bàn,
  sương ẩm nhẹ lan đều phòng 30–40 m², không khí dễ chịu hơn, đèn 7 màu dịu.
  Demo: châm nước, nhỏ tinh dầu, sương phun mịn, hẹn giờ tự tắt.
  Chỉ nói tạo ẩm/dễ chịu theo PDP — KHÔNG claim chữa bệnh/khỏi khô da/khỏi ho.
TÍNH NĂNG (chỉ từ PDP): bình chứa 500 ml; phủ 30–40 m²; siêu âm; 4 chế độ hẹn giờ + đèn LED 7 màu;
  tự tắt khi hết nước; 3–5 giọt tinh dầu cho mỗi 100 ml nước. Có loại 300ml, 500ml, trụ trong và trụ vân gỗ.
Rating 4.8★ (14.696 đánh giá); đã bán 151,6K (KHÔNG dùng số cũ 347,6K); tồn 13,6K.
Hoa hồng 10% — 21.500₫/đơn.
GÓC CŨ KHÔNG DÙNG LẠI: Ngủ ngon; Bàn làm việc thơm mát; Phòng khách thơm đón khách; Phòng thơm chung; Khử mùi bếp.
LƯU Ý CLAIM: KHÔNG claim chữa bệnh/khỏi khô da/khỏi ho. Đúng SKU hero 300ml trụ trắng.
```

### 12.3. Ví dụ brief 2 — Hộp vải (góc: Phòng nhỏ tiết kiệm chỗ)

```
SẢN PHẨM: Hộp vải đựng quần áo chăn màn khung thép 66L (Shop Tokoni), Product ID 1729649079007545884.
Hero SKU: Xanh Bi 66L (navy chấm bi).
GÓC VIDEO (bắt buộc, khác hẳn góc cũ): PHÒNG NHỎ TIẾT KIỆM CHỖ — GẤP GỌN KHI KHÔNG DÙNG.
  Phòng trọ/phòng nhỏ chật chội — nhân vật dựng hộp khi cần cất đồ, gấp phẳng cất gầm giường khi không dùng,
  xếp chồng tiết kiệm diện tích sàn.
  Demo: mở hộp từ dạng gấp phẳng, cho đồ vào, xếp chồng 2–3 hộp, gấp lại khi trống. KHÔNG quay trẻ em.
TÍNH NĂNG (chỉ từ PDP): vải Oxford + khung thép định hình; lót trong chống thấm/chống bụi/chống ẩm/chống mốc;
  tay cầm bên hông; gấp phẳng khi không dùng; khóa kéo; cửa trước trong suốt nhìn thấy đồ, lấy đồ không cần mở nắp;
  xếp chồng được; 66L, 50×40×33 cm, 1000 g; đựng quần áo, chăn màn, đồ chơi, sách. 5 màu, một cỡ.
Rating 4.7★ (8.563 đánh giá); đã bán 176,5K; tồn 115,7K. Hoa hồng 12% — 9.840₫/đơn.
GÓC CŨ KHÔNG DÙNG LẠI: Dọn nhà đón Giáng sinh; Phòng bé gọn gàng; Bảo quản khỏi ẩm mốc; Lấy đồ không lục tung; Đổi mùa.
LƯU Ý CLAIM: KHÔNG phóng đại chịu lực/chống thấm/chống ẩm/chống mốc vượt PDP. Sản phẩm một cỡ 66L.
```

### 12.4. Ví dụ brief 3 — Đèn LED (góc: Phòng khách sáng ấm)

```
SẢN PHẨM: Đèn LED Xương Cá Lõi Đồng 20M/30M/50M, Product ID 1737237290077750581.
Hero SKU: 20M Đa sắc (nhiều màu).
GÓC VIDEO (bắt buộc, khác hẳn góc cũ): PHÒNG KHÁCH SÁNG ẤM ĐÓN KHÁCH DỊP LỄ — QUẤN KỆ TỦ/TIVI.
  Quấn dây LED quanh kệ tivi/kệ sách phòng khách, buổi tối bật lên là phòng khách sáng ấm, đón khách dịp lễ.
  Demo: cuộn dây 20m, quấn kệ, cắm điện là sáng, đổi chế độ nhấp nháy.
  KHÔNG nhắc cắt dây; KHÔNG claim tiết kiệm 80% điện; tay khô khi cắm điện, không quay cận ổ cắm hở.
TÍNH NĂNG (chỉ từ PDP): lõi đồng nguyên chất; IP65; 20/30/50 m; chip LED tiết kiệm tới 80% điện;
  cắm là dùng; cắt được; dùng cho cây thông Noel / đào / mai / quất / nhà / shop / vườn.
Rating 4.9★ (58 đánh giá); đã bán 1,7K; tồn 36,8K. Hoa hồng 8% — 8.400₫/đơn.
GÓC CŨ KHÔNG DÙNG LẠI: Trang trí cửa sổ/ban công; Phòng ngủ ấm áp mùa đông; Quấn cây thông + dùng tiếp cho Tết; Quấn lan can cầu thang.
LƯU Ý CLAIM: KHÔNG đưa claim tiết kiệm 80% điện, KHÔNG demo test IP65, KHÔNG demo cắt-nối dây trong video
  (câu "cắt bớt cũng không hỏng" trong voice đã gây vi phạm — KHÔNG nhắc cắt dây dưới bất kỳ hình thức nào).
  Đúng SKU hero: 20M ĐA SẮC — ảnh warm-white chỉ là biến thể khác, không dùng làm hero.
```

### 12.5. Quy tắc viết brief
- Brief phải **đầy đủ trước khi gửi Gemini** — không gửi Gemini khi brief còn thiếu tính năng PDP hoặc chưa rõ SKU hero.
- **Tính năng PDP phải đã xác minh** — nếu tính năng chưa xác minh thì ghi "CHƯA XÁC MINH" và **không đưa vào brief** (Gemini không được dùng tính năng chưa xác minh).
- **Góc cũ phải liệt kê đủ** — nếu không liệt kê góc cũ, Gemini có thể viết trùng góc đã làm.
- **Lưu ý claim phải cụ thể** — ghi rõ tính năng nào không được nói, từ nào không được dùng, SKU nào không được nhầm. Không ghi chung chung "chú ý claim".

---

## 13. Trường hợp BLOCKED — khi nào KHÔNG viết kịch bản

**Không viết kịch bản khi chưa đủ điều kiện dưới đây. Báo slot CHỜ XÁC MINH và ghi rõ lý do, không tự viết kịch bản bằng dữ liệu chưa xác minh.**

| Điều kiện thiếu | Ví dụ thực tế | Hành động |
|---|---|---|
| Tính năng PDP **chưa xác minh** | File brief toàn "CHƯA XÁC MINH" (số lượng, kích thước, chất liệu, màu sắc...) | **Dừng.** Kịch bản CHỈ được dùng tính năng PDP đã xác minh, không bịa. Chờ xác minh xong mới viết. |
| **Không có ảnh hero / ảnh PDP** để gửi Gemini | Folder slot chỉ có file text, không có file ảnh | **Dừng.** Không có file để cấp cho Gemini thì không viết được. Chờ có ảnh mới viết. |
| **Đang có task khác viết kịch bản** cho cùng slot | Task khác đang chạy Gemini cho cùng video | **Dừng, chờ task kia báo lại.** Viết song song sẽ trùng/chồng chéo, 2 kịch bản khác nhau cho cùng 1 video. |
| Sản phẩm **chưa chốt** ở Bước 1 | Slot chưa có sản phẩm, hoặc sản phẩm đang CHỜ XÁC MINH | **Dừng.** Chỉ viết kịch bản cho sản phẩm đã chốt. |
| Kịch bản đã viết bằng **prompt cũ** (không hook mạnh, không guardrail giá) | Kịch bản viết bằng prompt 05/12 04:55 | **Viết lại** bằng prompt v3 + prompt #2 (mục 2–3). Không dùng kịch bản cũ. |

**Ví dụ BLOCKED thực tế (ngày 06/12):** slot 11h Set 12 quả Châu trang trí Noel — (a) tính năng PDP chưa xác minh trong staging (toàn "CHƯA XÁC MINH"); (b) folder slot không có ảnh hero/PDP (chỉ có file text); (c) task khác đang chạy Gemini cho slot này. Hành động: chờ task kia báo lại. Khi task xong: nếu script đã viết bằng prompt cũ → viết lại bằng prompt v3 + prompt #2. Nếu vẫn chưa xác minh được tính năng/ảnh → slot vẫn CHỜ XÁC MINH, dùng phương án dự phòng (sản phẩm khác đã chốt cho slot đó).

---

## 14. Lưu trữ file — script.md và script-tagged.md đi đâu

| File | Lưu ở đâu |
|---|---|
| `script.md` (bản thường) | Folder slot của video (cả bản local staging và folder slot trên Drive) |
| `script-tagged.md` (bản tagged) | Cùng folder slot với `script.md` (cả local và Drive) |

- **Lưu cả 2 bản ngay sau khi viết xong và kiểm tra đạt** — không để kịch bản chỉ nằm trong chat Gemini (chat có thể mất, hết hạn, hoặc khó tìm lại).
- **Đặt tên file đúng:** `script.md` (bản thường) và `script-tagged.md` (bản tagged) — không đặt tên khác, không thêm hậu tố ngày/giờ (dễ nhầm bản).
- **Báo lại sau khi lưu:** link phiên chat Gemini, số từ kịch bản thường + kịch bản tagged, và **nội dung đầy đủ cả 2 bản** (thường + tagged) — để người nhận kiểm tra lại mà không cần mở lại chat Gemini.

---

## 15. Script kèm theo

### 15.1. `scripts/check-script.py` — Kiểm tra kịch bản thường
- **Dùng để:** kiểm tra `script.md` có vi phạm gì không trước khi bàn giao cho Flow.
- **Kiểm tra:** giá chính xác (số giá thật), dạng giá cấm ("chỉ còn hơn/chỉ hơn/còn hơn + số", "chưa đến XXX cá"), từ tuyệt đối ("cực kỳ", "số 1", "100%", "tốt nhất", "cam kết"), tag ElevenLabs/SSML (không được có trong bản thường), độ dài ước lượng (số từ → giây, cảnh báo nếu ngoài 30–45s), có CTA cuối video không (câu cuối có nhắc giỏ hàng/mua/bấm không).
- **Cách dùng:** `python3 check-script.py script.md` hoặc `python3 check-script.py --file script.md --price 178000` (truyền giá live để kiểm tra dạng CHE có đúng không — ví dụ: giá 178.000₫ thì dạng CHE đúng là "1xx cá"; nếu script viết "2xx cá" thì sai).
- **Kết quả:** PASS / FAIL + liệt kê từng lỗi (dòng nào, lỗi gì). FAIL thì bắt Gemini sửa (mục 11.3).

### 15.2. `scripts/check-tagged.py` — Kiểm tra kịch bản tagged
- **Dùng để:** kiểm tra `script-tagged.md` có đúng quy tắc lệnh cảm xúc không, và có giữ nguyên nội dung bản thường không.
- **Kiểm tra:** chỉ dùng lệnh trong bảng mục 3.3 (lệnh lạ → FAIL); thẻ đóng đủ cho `[emphasis]`, `[slow]`, `[fast]` (thiếu thẻ đóng → FAIL); không lồng tag chéo sai thứ tự (→ FAIL); không tag ElevenLabs/SSML; nội dung voice (bỏ hết lệnh cảm xúc) **giống hệt** `script.md` (số từ bằng nhau, từng từ giống nhau — cho phép khác biệt dấu câu do Gemini thêm khi gắn lệnh); không thêm con số giá nào.
- **Cách dùng:** `python3 check-tagged.py script-tagged.md script.md` (file tagged trước, file thường sau).
- **Kết quả:** PASS / FAIL + liệt kê từng lỗi. FAIL thì bắt Gemini sửa (mục 11.3).

### 15.3. Quy tắc dùng script
- Script là **công cụ hỗ trợ kiểm tra kỹ thuật**, không thay thế kiểm tra bằng mắt ở mục 11 (claim PDP, đúng SKU, góc đúng slot phải kiểm tra bằng tay).
- Chạy script cho **mọi kịch bản** trước khi bàn giao — không bàn giao kịch bản chưa chạy qua script.
- Nếu script báo PASS nhưng kiểm tra bằng mắt phát hiện lỗi (ví dụ: claim sai PDP, nhầm SKU) thì **kiểm tra bằng mắt thắng** — bắt Gemini sửa.

---

## 16. Cần lấy từ khách hàng lúc setup (không có sẵn trong skill)

Skill này không chứa thông tin tài khoản. Khi setup cho khách hàng mới, lấy các thông tin sau từ khách hàng (chỉ lấy, không ghi sẵn giá trị thật vào skill):

| Thông tin cần lấy | Dùng để làm gì |
|---|---|
| Tài khoản Gemini (tài khoản Google có gói cao cấp) | Để viết kịch bản bằng Gemini, model "Hydrogen High" |
| Giọng đọc Voice Studio đã clone sẵn | Để Antigravity đọc giọng mới theo kịch bản tagged (không clone lại cho từng video) |
| Nhân vật cố định của kênh (ảnh nhân vật) | Để Flow làm clip đúng nhân vật (không đổi nhân vật theo video) |
| Tài khoản TikTok + Showcase | Để biết sản phẩm nào đã có trong Showcase (kịch bản viết cho sản phẩm chưa có trong Showcase thì không đăng được) |
| Quy tắc riêng của khách hàng (nếu có) | Ví dụ: mức giá che khác v4, từ cấm riêng, giọng điệu riêng — ghi đè lên quy tắc mặc định trong skill và ghi rõ đã ghi đè |

**Bảo mật:** không ghi mật khẩu, mã xác minh, hay thông tin đăng nhập vào skill hay bất kỳ file nào của bộ skill. Thông tin đăng nhập chỉ dùng lúc setup qua kênh bảo mật riêng, không lưu trong skill.

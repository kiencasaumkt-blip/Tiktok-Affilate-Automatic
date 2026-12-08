# BỘ PROMPT GEMINI + ANTIGRAVITY — CÂU LỆNH CHO MUSE LÀM THEO

> **Dùng kèm bộ skill plugin TikTok Shop Affiliate (đặc biệt: `tiktok-viet-kich-ban`, `tiktok-lam-video-flow`, `tiktok-lam-antigravity`, `tiktok-lam-drive`).**
> **Các prompt dưới đây viết nguyên văn, không sửa chữ nào. Copy đúng khối lệnh trong từng bước.**
> **Lưu ý kênh:** prompt và quy trình là chung cho mọi kênh. Tài khoản TikTok / nhân vật / giọng Voice Studio / tài khoản Google / folder Drive / sản phẩm thì dùng CỦA KÊNH ĐÓ, không copy của kênh khác.
> - Nhân vật cố định của kênh: [lấy từ khách ở bước setup].
> - Giọng đọc Voice Studio đã clone sẵn của kênh: [lấy từ khách ở bước setup — voice clone ID + tên giọng].

---

## PHẦN 1: GEMINI — VIẾT KỊCH BẢN (làm trước, cho mỗi video)

### Bước 1: Chuẩn bị
Gửi ảnh sản phẩm + thông tin sản phẩm đã xác minh (tên, giá live, rating, shop, hoa hồng, tính năng) vào phiên chat Gemini. Dùng model **"Hydrogen High"** (tên đầy đủ có thể hiển thị là "Gemini 4 Hydrogen High" — thấy tên đó thì chọn luôn, không dừng hỏi).

### Bước 2: Dán prompt v3 (nguyên văn, không sửa chữ nào — đã gồm guardrail giá ở cuối)

```
Hình ảnh sp và thông tin sản phẩm đã gửi. Dựa vào thông tin sản phẩm, hãy dùng skill @humanizer viết cho tôi kịch bản tầm 40s theo phương pháp AIDA, ngôn ngữ phải tự nhiên (tránh tạo cảm giác mình đang bán hàng lùa khách) và thực tế đánh trúng nỗi đau khách hàng. Kịch bản phải có hook thật mạnh để thu hút người xem nhé. (kiểu những hành động bất ngờ, hay giật gân, la hét,....) Viết nguyên voice thôi nhưng voice, ko cần những thứ rườm rà khác.

Nếu kịch bản nhắc đến giá, CHỈ dùng dạng CHE (masked): giá 70.000–99.000₫ nói 'vài chục nghìn' / 'mấy chục nghìn' (không con số); giá khác dùng chữ số đầu + 'x'/'xx' — ví dụ 178.000₫ → 'chỉ 1xx cá', 56.000₫ → '5x cá', 234.000₫ → '2xx cá'. TUYỆT ĐỐI KHÔNG viết giá chính xác, không 'chỉ còn hơn/chỉ hơn/còn hơn + số', không 'chưa đến XXX cá' với XXX cụ thể.
```

### Bước 3: Lưu kịch bản thường
Chờ Gemini viết xong kịch bản thường. Lưu thành file **`script.md`** (bản thường — bản này cho **Flow**).

### Bước 4: Dán prompt #2 (nguyên văn, cùng đoạn chat với Gemini — ngay sau khi Gemini viết xong kịch bản thường)

```
Đây là bộ lệnh cảm xúc của voice studio. Hãy xem xét và thêm những câu lệnh cảm xúc này vào kịch bản cho tôi sao cho lôi cuốn và giật gân và có độ hook mạnh.
```

### Bước 5: Lưu kịch bản đã gắn lệnh cảm xúc
Lưu bản đã gắn lệnh cảm xúc thành file **`script-tagged.md`** (bản tagged — bản này cho **Antigravity**). Hai bản khác nhau, không được trộn, không gửi nhầm.

### Bộ lệnh cảm xúc Voice Studio (Gemini dùng để gắn vào kịch bản)

| Lệnh | Tác dụng |
|---|---|
| `[pause]` | Ngắt nghỉ ngắn |
| `[pause 500ms]` | Ngắt nghỉ đúng 500ms |
| `[pause 1.5s]` | Ngắt nghỉ 1,5 giây |
| `[emphasis]...[/emphasis]` | Nhấn mạnh một cụm — gắn thẻ cho CẢ CỤM, không gắn 1 từ |
| `[slow]...[/slow]` | Đọc chậm một đoạn |
| `[fast]...[/fast]` | Đọc nhanh một đoạn |
| `[laughter]` | Cười |
| `[sigh]` | Thở dài |
| Dấu `...` | Ngắt nghỉ hồi hộp |
| Dấu `!` | Tăng năng lượng |
| Xuống dòng | Lấy hơi |

**CẤM:**
- **KHÔNG dùng tag kiểu ElevenLabs** (`[excited]`, `[whispers]`, `[happy]`, ...) — Voice Studio sẽ ĐỌC TO các tag này thành lời, hỏng audio.
- **KHÔNG dùng tag SSML XML** (`<emphasis>`, `<break>`, ...) — chưa xác minh, có thể bị đọc to.

### Lưu ý khi dùng Gemini
- Không ép số từ, không cấm từ cụ thể — để Gemini viết tự do theo prompt.
- Hook mạnh (bất ngờ/giật gân/la hét) vẫn phải tuân thủ luật chống vi phạm — không vật nguy hiểm, không mặt/giọng thật/trẻ em, không từ tuyệt đối.
- Một phiên chat / một video — không dùng chung phiên cho nhiều sản phẩm.
- "@humanizer" là skill/kỹ thuật viết tự nhiên trong môi trường Gemini của người dùng gốc. Nếu môi trường Gemini của bạn không có skill tên "@humanizer": giữ nguyên prompt (đừng tự bịa skill thay thế) — phần còn lại của prompt đã đủ để Gemini hiểu.

---

## PHẦN 2: ANTIGRAVITY — DỰNG VIDEO (làm sau khi có kịch bản)

### Bước 1: Mở conversation mới
Mở conversation Antigravity **MỚI** cho video này. **Mỗi video một conversation riêng**, không dùng chung một conversation cho nhiều video (sẽ tràn context, agent quên/lẫn video).

### Bước 2: Cài Voice Studio + kiểm tra health (bắt buộc, làm TRƯỚC khi dựng)
- Cài Voice Studio **TRƯỚC TIÊN** trong conversation mới.
- Kiểm tra health: GET `http://localhost:3900/health` phải trả về `status: "ok"`, và GET `http://localhost:3900/setup/status` phải có `models_ready: true`.
- **Chỉ khi health OK mới gửi lệnh dựng.** KHÔNG dựng khi Voice Studio chưa sẵn sàng.
- Nếu health FAIL: cài/khởi động lại Voice Studio TRONG conversation đó rồi kiểm tra lại; không mở conversation mới để "fix" khi health fail.
- Voice clone: dùng voice đã clone sẵn **của kênh đó**, không clone lại cho từng video.
  - Voice clone của kênh: [lấy từ khách ở bước setup — voice clone ID + tên giọng].
  - **Không dùng nhầm voice của kênh khác.**

### Bước 3: Chuẩn bị source
Đưa toàn bộ source lên folder slot trên Drive của video (clip Flow + clip trám, phải là **file thật**). Antigravity **không tự tải clip qua URL** được (trình duyệt của nó không đăng nhập Google, lỗi 403).

### Bước 4: Gửi MỘT LỆNH DUY NHẤT (nguyên văn, không sửa chữ nào)
Gửi toàn bộ source + kịch bản **TAGGED** (`script-tagged.md`) + prompt v2 dưới đây trong **MỘT LỆNH DUY NHẤT**:

```
Đây là source và kịch bản tôi đã gửi cho bạn. Sử dụng Skill Editfortiktok để edit toàn bộ video từ kịch bản và source tôi cung cấp. Sử dụng Remotion để dựng video và Skill Voice Studio để tạo giọng đọc mới theo kịch bản, có nhấn nhá, ngắt nghỉ và tốc độ phù hợp với hình ảnh. Tắt hoàn toàn âm thanh gốc của Flow và footage thật. Tuân thủ tuyệt đối preset text căn giữa, Stroke đen, Shadow đen, LUT Action 5 cường độ 35% và thông số xuất video trong Skill. edit video phải thêm đầy đủ các hiệu ứng chuyển cảnh, sound effect, cảnh trám ,..... Tự kiểm chứng toàn bộ video sau khi render. Nếu phát hiện lỗi thì sửa lại trước khi bàn giao file final.mp4.
```

### Bước 5: Kiểm tra final + QC
Antigravity dựng xong thì kiểm tra final, làm Final-QC, fix nếu lỗi (tối đa 2 lượt fix).

### Lưu ý khi dùng Antigravity
- **Không dùng skill Antigravity v4.1 cũ / prompt 01:32 nữa.** Dùng Skill Editfortiktok + prompt v2 ở Bước 4.
- Model Antigravity là **"Neon High"** (tên đầy đủ có thể hiển thị là "Gemini 4 Neon High"). **Đừng nhầm với "Hydrogen High"** (đó là model Gemini viết kịch bản, không phải model Antigravity).
- Kịch bản gửi kèm Antigravity là bản **TAGGED** (`script-tagged.md`). Flow dùng bản **THƯỜNG** (`script.md`). Không gửi nhầm.
- Nếu Antigravity báo lỗi: mô tả đúng lỗi đó cho Antigravity và bảo nó tự sửa lỗi.

---

## TÓM TẮT LUỒNG LÀM VIỆC (1 video)

```
1. Gemini (prompt v3 + guardrail)  →  script.md (bản thường)
2. Gemini (prompt #2)              →  script-tagged.md (bản tagged)
3. Flow dùng script.md             →  clip Flow (flow-canh-C1.mp4 ...)
4. Tìm clip trám + đưa toàn bộ source lên Drive folder slot
5. Antigravity (conversation mới → cài Voice Studio → health OK → 1 lệnh prompt v2 + script-tagged.md)
                                   →  final.mp4
6. Final-QC → fix nếu cần (tối đa 2 lượt) → đăng
```

*Cập nhật lần cuối: 06/12/2026. Prompt Gemini v3 (03:49) + prompt #2 (03:50) + prompt Antigravity v2 (05/12 20:20) + quy tắc giá che v4 (06/12 05:24) + quy tắc mỗi video một conversation riêng (06/12 17:04).*

> **Bản đã khử thông tin tài khoản (đợt 2, 08/12/2026):** mọi giá trị thuộc về tài khoản trong file gốc (tên kênh TikTok, voice clone ID/tên giọng) đã được thay bằng placeholder `[lấy từ khách ở bước setup]`. Toàn bộ prompt (v3, #2, Antigravity v2) và mọi quy tắc giữ nguyên văn, không sửa chữ nào.

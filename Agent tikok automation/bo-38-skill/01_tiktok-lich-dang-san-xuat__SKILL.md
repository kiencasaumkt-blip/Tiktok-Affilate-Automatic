---
name: tiktok-lich-dang-san-xuat
description: Lịch đăng 10 video/ngày và quy trình sản xuất video TikTok Shop đầy đủ — từ chọn sản phẩm, viết kịch bản bằng Gemini, làm clip bằng Google Flow, dựng bằng Antigravity, đến Final-QC v4.1. Dùng cho kênh TikTok Shop affiliate.
---

# SKILL: LỊCH ĐĂNG VÀ SẢN XUẤT VIDEO TIKTOK SHOP

> **Phạm vi:** Bộ skill này chỉ bao quát **lịch đăng** và **sản xuất video** (làm video từ đầu đến khi đạt QC, sẵn sàng đăng). Quy trình **đăng bài** (TikTok Studio, caption, hashtag, nhạc nền, giỏ hàng) là bộ skill riêng. Quy trình **chọn sản phẩm** chi tiết (bộ lọc cứng, phương pháp win, GMV Max) là bộ skill riêng — ở đây chỉ nhắc đến mức cần thiết cho sản xuất.
>
> **KHÔNG CÓ THÔNG TIN TÀI KHOẢN TRONG SKILL NÀY:** Bộ skill này **không chứa bất kỳ thông tin tài khoản nào** — không tên tài khoản, không email, không mật khẩu, không mã bí mật, không ID tài khoản, không ID voice clone, không ID folder Drive, không tên kênh cụ thể. Mọi thông tin tài khoản đều do **khách cung cấp lúc setup** (xem mục 9 để biết cần lấy những thông tin gì từ khách). Khi dùng skill này, agent dùng tài khoản của chính khách đó, không dùng tài khoản của ai khác.

---

## 1. TỔNG QUAN

- Mỗi ngày đăng **10 video**.
- Sản xuất làm **trước** ngày đăng: bắt đầu từ **23h00 hôm trước**, làm đủ 10 video của ngày hôm sau.
- Mỗi video phải có **hook / góc / demo thật sự khác nhau**. Các video trong ngày **không bắt buộc** phải là sản phẩm khác nhau, nhưng **không bao giờ đăng lại** video cũ.
- Video nào **đạt Final-QC** mới được đăng. **Không hạ chất lượng để kịp giờ** — muộn thì đăng muộn sau khi QC đạt.
- Một video bị lỗi **không làm ảnh hưởng** các video khác. Lưu trạng thái theo từng giai đoạn để có thể tiếp tục từ chỗ dừng.

---

## 2. LỊCH ĐĂNG — 10 VIDEO/NGÀY

### 2.1. Khung giờ cố định (múi giờ Asia/Ho_Chi_Minh)

| Loại slot | Các khung giờ |
|---|---|
| **Tối ưu hoa hồng** | **0h30, 2h30, 6h30, 13h, 15h30, 20h30** |
| **Event** | **8h30, 11h30, 18h30, 22h30** |

- Tổng cộng 10 slot/ngày, giờ cố định, không đổi theo ngày.
- Slot **Event** (8h30, 11h30, 18h30, 22h30) phải theo sự kiện/mùa sắp tới (ví dụ Giáng sinh → sản phẩm Giáng sinh). Không bịa Event. Nếu không có Event phù hợp thì dùng nhu cầu theo mùa / dọn nhà / mega sale / chiến dịch có lợi đã xác minh; nếu vẫn không có thì báo slot trống và đề xuất thay bằng slot Tối ưu hoa hồng.
- **Cửa sổ Event:** quét lịch Việt Nam **60 ngày tới mỗi ngày**; nghiên cứu trước **30–45 ngày** (Tết: **45–60 ngày**); thử trước **14–28 ngày**. Dừng khi khách không còn nhận hàng kịp hoặc nhu cầu đã giảm.
- Slot **Tối ưu hoa hồng** chọn sản phẩm theo bộ lọc cứng + phương pháp win (xem mục 4.1 và skill chọn sản phẩm).

### 2.2. Quy tắc sản phẩm theo slot

- **0h30 + 2h30: sản phẩm Gen Z.** Nghiên cứu và chọn sản phẩm Gen Z thật sự mua, không nhất thiết là Home & Living.
- **8 slot còn lại: Home & Living.**
- Bộ lọc cứng áp dụng cho **mọi** slot, không hạ chuẩn:
  - Điểm sản phẩm ≥ 4.5 (nếu có hiển thị), nếu không thì rating ≥ 4.5 sao.
  - Shop ≥ 4.7 sao trong mọi trường hợp.
  - Hoa hồng ≥ 5%.
  - Nếu không có sản phẩm đạt chuẩn thì báo slot trống / CHỜ XÁC MINH, không chọn sản phẩm cao nhất làm thay thế.

### 2.3. Đặt tên folder theo ngày và theo slot

- Folder ngày trên Drive đặt theo **ngày đăng**, dạng `video DD/MM/YYYY` (ví dụ `video 07/12/2026`).
- Folder con trong folder ngày đặt theo slot, dạng `video 0h30`, `video 2h30`, `video 6h30`, `video 8h30`, `video 11h30`, `video 13h`, `video 15h30`, `video 18h30`, `video 20h30`, `video 22h30` (không thêm hậu tố).
- Mọi file của một video (kịch bản, source, final, phiếu QC (`phieu-qc.md`), SRT (`final.srt`), bảng đồng bộ (`bang-dong-bo.md`)) nằm trong folder slot của video đó.

### 2.4. Tuần winner (review Chủ nhật 00:00)

- **Chủ nhật 00:00** xem lại video tuần trước, chọn sản phẩm của video có **NHIỀU ĐƠN NHẤT** (số đơn đã xác minh).
- Tuần sau làm **5 video về đúng sản phẩm đó**, rải ngẫu nhiên, **tối đa 1 video/ngày**, nằm **trong 10 video/ngày** (không làm thêm ngoài 10 video).
- Nếu tuần trước **không có đơn nào được xác minh thì KHÔNG CÓ WINNER** — tuần sau chạy bình thường, không ép chọn sản phẩm winner.
- Đã ghi nhận: tuần 29/11–05/12 **KHÔNG CÓ WINNER** (không có đơn nào được xác minh) nên tuần 07–13/12 chạy bình thường.

### 2.5. Quét sự kiện / chiến dịch TikTok Shop hằng ngày

- Quét sự kiện/chiến dịch TikTok Shop **hằng ngày**; chỉ tham gia chiến dịch có lợi cho công việc.
- Trước khi tham gia phải xác minh: quyền tham gia, SKU đủ điều kiện, hạn chót, hoa hồng, điều kiện nội dung.

---

## 3. SẢN XUẤT — THỜI GIAN VÀ THỨ TỰ

### 3.1. Thời gian bắt đầu

- Sản xuất **bắt đầu tự động lúc 23h00 hôm trước** (giờ Asia/Ho_Chi_Minh).
- Làm đủ **10 video của ngày hôm sau** trong một ca sản xuất.

### 3.2. Thứ tự làm video

- Làm theo **thứ tự slot**, **0h30 làm trước**, rồi đến 2h30, 6h30, 8h30, 11h30, 13h, 15h30, 18h30, 20h30, 22h30.
- Làm xong slot nào thì video đó sẵn sàng để đăng đúng giờ của slot đó.

### 3.3. Quy tắc đăng muộn

- Nếu một video chưa xong kịp giờ slot của nó: **đăng muộn sau khi QC đạt**, vẫn ghi khung giờ kế hoạch khi báo cáo.
- **Không hạ chất lượng để kịp giờ.** Chất lượng trên lịch trình.

### 3.4. Quy tắc video khác nhau

- Mỗi video phải có **hook / góc / demo thật sự khác nhau**, kể cả khi cùng một sản phẩm.
- **Không bao giờ đăng lại** video cũ, không đăng trùng video đã đăng.
- Trước khi đăng, kiểm tra video chưa đăng trùng trong ngày.

---

## 4. QUY TRÌNH SẢN XUẤT CHI TIẾT (5 BƯỚC)

Mỗi video đi qua đúng 5 bước, theo thứ tự. Không bỏ bước, không đảo thứ tự.

1. **Chọn sản phẩm** (mục 4.1)
2. **Viết kịch bản bằng Gemini** (mục 4.2)
3. **Google Flow làm clip** (mục 4.3)
4. **Antigravity dựng video** (mục 4.4)
5. **Final-QC v4.1** (mục 4.5)

### 4.1. Bước 1 — Chọn sản phẩm

- Chọn sản phẩm cho slot đó theo **bộ lọc cứng** (mục 2.2) + **phương pháp chọn sản phẩm win** (xem skill chọn sản phẩm riêng).
- **Xác minh trước khi khóa sản phẩm:** sản phẩm còn đang bán (còn hàng, đang hoạt động) và còn đủ điều kiện làm affiliate.
- **Không chọn sản phẩm vi phạm:** không hàng nhái / trông như hàng giả, không sản phẩm có nguy cơ vi phạm chính sách, không SKU mồi giá, không shop có nhiều lỗi nghiêm trọng lặp lại, không shop không đáng tin, không sản phẩm hết hàng.
- Thu thập đầy đủ **thông tin sản phẩm** (tên, giá, tính năng, hình ảnh, rating, shop, hoa hồng) để đưa vào bước viết kịch bản.
- Chỉ nói tính năng **có trong trang sản phẩm của shop, đúng từng chữ**. Không bịa tính năng.

### 4.2. Bước 2 — Viết kịch bản bằng Gemini

#### 4.2.1. Tài khoản và model

- Dùng **Gemini** trên tài khoản Google **Ultra của khách** (xem mục 5.1).
- Model: **Hydrogen High** (kiểm tra lại tên model lúc chạy — có thể hiển thị là "Gemini 4 Hydrogen High", cùng một model).
- **Một phiên chat / một video** — mở phiên chat Gemini mới cho mỗi video, không dùng chung phiên cho nhiều sản phẩm (dùng chung sẽ lẫn context, Gemini viết nhầm sản phẩm).
- **Không dùng ChatGPT** để viết kịch bản.

#### 4.2.2. Prompt v3 — Viết kịch bản (gửi đúng nguyên văn)

Gửi hình ảnh sản phẩm + thông tin sản phẩm vào chat Gemini, rồi gửi prompt này **đúng nguyên văn** — prompt v3 **đã gồm guardrail giá ở đoạn 2**, gửi **cùng một lần**, không tách guardrail gửi riêng sau:

```
Hình ảnh sp và thông tin sản phẩm đã gửi. Dựa vào thông tin sản phẩm, hãy dùng skill @humanizer viết cho tôi kịch bản tầm 40s theo phương pháp AIDA, ngôn ngữ phải tự nhiên (tránh tạo cảm giác mình đang bán hàng lùa khách) và thực tế đánh trúng nỗi đau khách hàng. Kịch bản phải có hook thật mạnh để thu hút người xem nhé. (kiểu những hành động bất ngờ, hay giật gân, la hét,....) Viết nguyên voice thôi nhưng voice, ko cần những thứ rườm rà khác.

Nếu kịch bản nhắc đến giá, CHỈ dùng dạng CHE (masked): giá 70.000–99.000₫ nói 'vài chục nghìn' / 'mấy chục nghìn' (không con số); giá khác dùng chữ số đầu + 'x'/'xx' — ví dụ 178.000₫ → 'chỉ 1xx cá', 56.000₫ → '5x cá', 234.000₫ → '2xx cá'. TUYỆT ĐỐI KHÔNG viết giá chính xác, không 'chỉ còn hơn/chỉ hơn/còn hơn + số', không 'chưa đến XXX cá' với XXX cụ thể.
```

**Quy tắc giá trong kịch bản (price guardrail — bắt buộc, là đoạn 2 của prompt v3):**
- Guardrail là **đoạn 2 của prompt v3** — gửi **CÙNG prompt v3 trong một lần gửi**. Không gửi prompt v3 trước rồi nhắc guardrail sau.
- Nếu kịch bản nhắc giá thì **chỉ dùng dạng giá che** (xem mục 6.3): **không viết giá chính xác**; giá 70.000–99.000₫ nói "vài chục nghìn" / "mấy chục nghìn" (không con số); giá khác dùng chữ số đầu + "x"/"xx" (178.000₫ → "chỉ 1xx cá"). Dạng che chứa chữ số đầu (ví dụ "1" trong "1xx cá") nên yêu cầu đúng là **không có giá chính xác** — không phải cấm mọi chữ số trong câu nhắc giá.
- **Không áp thêm giới hạn nào khác lên Gemini** ngoài guardrail giá. Hook vẫn phải tuân thủ quy tắc chống vi phạm (mục 6.2).

#### 4.2.3. Prompt #2 — Thêm lệnh cảm xúc Voice Studio (gửi sau khi có kịch bản, cùng chat)

Sau khi Gemini viết xong kịch bản, gửi prompt này **đúng nguyên văn** (cùng chat với Gemini):

> Đây là bộ lệnh cảm xúc của voice studio. Hãy xem xét và thêm những câu lệnh cảm xúc này vào kịch bản cho tôi sao cho lôi cuốn và giật gân và có độ hook mạnh.

#### 4.2.4. Bộ lệnh cảm xúc Voice Studio (được phép dùng)

| Lệnh | Cách dùng |
|---|---|
| `[pause]` | Ngắt nghỉ ngắn |
| `[pause 500ms]` | Ngắt nghỉ 500 mili giây |
| `[pause 1.5s]` | Ngắt nghỉ 1.5 giây |
| `[emphasis]...[/emphasis]` | Nhấn mạnh cả cụm từ bên trong |
| `[slow]...[/slow]` | Đọc chậm đoạn bên trong |
| `[fast]...[/fast]` | Đọc nhanh đoạn bên trong |
| `[laughter]` | Tiếng cười |
| `[sigh]` | Tiếng thở dài |

- **Nhịp bằng dấu câu:** `...` tạo hồi hộp, `!` tạo năng lượng, xuống dòng = lấy hơi.
- **CẤM:** Không dùng tag kiểu ElevenLabs (`[excited]`, `[whispers]`, `[happy]`, ...) — các tag đó sẽ bị đọc thành lời. Không dùng tag SSML dạng XML.

#### 4.2.5. Lưu kịch bản — 2 file

- **Flow nhận kịch bản TRƠN (không tag):** lưu thành `script.md`.
- **Antigravity nhận kịch bản ĐÃ GẮN TAG cảm xúc:** lưu thành `script-tagged.md`.
- Cả 2 file đều lưu ở **thư mục gốc của folder slot** trên Drive.

### 4.3. Bước 3 — Google Flow làm clip

#### 4.3.1. Flow tạo 100% clip theo kịch bản

- **Google Flow** tạo **100% clip theo kịch bản** (clip cho từng cảnh trong kịch bản).
- Clip của Flow: **không thoại, không lip-sync**, chỉ có âm thanh sản phẩm / hành động / môi trường.
- Số clip = số cảnh suy ra từ kịch bản, **không ép buộc phải là 8 cảnh**.
- Đặt tên clip theo dạng `flow-canh-C1.mp4`, `flow-canh-C2.mp4`, ... theo số thứ tự cảnh.
- **Không dùng Muse AI để tạo video** (đã bị chặn HTTP 403 `video_not_available`, kéo dài).

#### 4.3.2. Cảnh trám (filler)

- **Đồng thời** với việc Flow làm clip, tìm thêm **nhiều cảnh trám** (filler) trên mạng.
- Cảnh trám: **sản phẩm hiện rõ trong khung hình, ít người**.
- Lưu cảnh trám trong thư mục con `canh-tram` của folder slot, đặt tên `tram-[NN].mp4` (ví dụ `tram-01.mp4`), kèm file `manifest-tram.md` liệt kê các cảnh trám.
- **Gửi TẤT CẢ** (clip Flow + cảnh trám) sang Antigravity.
- **Không có cổng tỉ lệ (ratio gate):** không FAIL / không BLOCK vì tỉ lệ trám. Chỉ ghi lại tỉ lệ thực tế T/R/A (tỉ lệ clip theo kịch bản / cảnh trám / ...).

#### 4.3.3. Nguồn clip

- Nguồn clip của kịch bản lưu ở **thư mục gốc của folder slot**.
- Cảnh trám lưu trong thư mục con `canh-tram`.
- **Antigravity không tự tải clip qua URL** được (trình duyệt của nó không đăng nhập Google, lỗi 403) — source gửi Antigravity phải là **file thật** đã có trên Drive (clip Flow + cảnh trám), không gửi link/URL để Antigravity tự tải.
- **Luân phiên đều credit Flow** giữa các tài khoản Ultra của khách (xem mục 5.1).

### 4.4. Bước 4 — Antigravity dựng video

#### 4.4.1. Quy tắc conversation — MỖI VIDEO MỘT CONVERSATION RIÊNG

- **Mỗi video có một conversation Antigravity riêng. KHÔNG BAO GIỜ dùng chung một conversation cho nhiều video.**
- Trong **mỗi conversation mới**, làm theo đúng thứ tự: **cài Voice Studio TRƯỚC, kiểm tra health OK, RỒI MỚI dựng video**.
- Model Antigravity là **"Neon High"** (tên đầy đủ có thể hiển thị là "Gemini 4 Neon High"). **Đừng nhầm với "Hydrogen High"** — đó là model Gemini viết kịch bản (mục 4.2.1), không phải model Antigravity.
- Voice Studio chỉ chạy trong **một conversation / một máy ảo (VM)**. Conversation mới = VM mới, chưa có Voice Studio, chưa có voice database.

#### 4.4.2. Cài Voice Studio và kiểm tra health (làm TRƯỚC khi dựng)

Trong mỗi conversation Antigravity mới, **trước khi dựng video**:
1. Cài Voice Studio.
2. Kiểm tra health OK bằng 2 cách:
   - GET `localhost:3900/health` trả về status `"ok"`.
   - GET `/setup/status` trả về `models_ready: true`.
3. Chỉ khi **cả 2 đều OK** mới bắt đầu dựng video.
- Nếu health **không OK**: cài/khởi động lại Voice Studio **TRONG conversation đó** rồi kiểm tra lại; **không mở conversation mới** để "fix" khi health fail.

#### 4.4.3. Voice clone

- Voice Studio dùng **một voice clone nhất quán của kênh** cho mọi video (voice clone do khách cung cấp lúc setup — xem mục 9).
- Voice Studio **đọc lại 100% giọng** từ kịch bản đã gắn tag cảm xúc, tự nhiên / có cảm xúc, có nhấn nhá, ngắt nghỉ và tốc độ phù hợp với hình ảnh. **Không bắt chước giọng của Flow.**
- **Tắt hoàn toàn âm thanh gốc** của Flow và của footage thật.
- **Một giọng Việt duy nhất** cho mỗi video. Chuẩn hóa âm thanh: **−16 LUFS**, true peak **≤ −1 dBTP**. **Không chồng 2 giọng** lên nhau.
- Phụ đề theo **timestamp của giọng mới** (giọng Voice Studio), không theo timestamp của giọng Flow.

#### 4.4.4. Antigravity prompt v2 — Dựng video (gửi đúng nguyên văn, MỘT LỆNH DUY NHẤT)

Gửi **tất cả source + kịch bản đã gắn tag + prompt dưới đây trong MỘT lệnh duy nhất**:

> Đây là source và kịch bản tôi đã gửi cho bạn. Sử dụng Skill Editfortiktok để edit toàn bộ video từ kịch bản và source tôi cung cấp. Sử dụng Remotion để dựng video và Skill Voice Studio để tạo giọng đọc mới theo kịch bản, có nhấn nhá, ngắt nghỉ và tốc độ phù hợp với hình ảnh. Tắt hoàn toàn âm thanh gốc của Flow và footage thật. Tuân thủ tuyệt đối preset text căn giữa, Stroke đen, Shadow đen, LUT Action 5 cường độ 35% và thông số xuất video trong Skill. edit video phải thêm đầy đủ các hiệu ứng chuyển cảnh, sound effect, cảnh trám,..... Tự kiểm chứng toàn bộ video sau khi render. Nếu phát hiện lỗi thì sửa lại trước khi bàn giao file final.mp4.

- **Bản nguyên văn đầy đủ của prompt v2** (cùng prompt v3 + prompt #2) xem skill Prompt Gemini & Antigravity — file `prompts.md` (bản chuẩn dùng chung cho cả bộ plugin).
- **Không dùng skill Antigravity v4.1 đã cài sẵn** / file PROMPT.md của nó. (Skill Drive vẫn tuân theo.)
- Nếu Antigravity gặp lỗi: **tìm đúng lỗi** hoặc **mô tả đúng lỗi cho Antigravity và bảo Antigravity tự sửa lỗi đó**.

#### 4.4.5. Text preset — BẮT BUỘC (thiếu Stroke hoặc Shadow = QC FAIL)

- **Vị trí:** Text căn giữa. Highlight + Subtitle căn giữa, x = 540, chiều rộng tối đa 820px.
- **Highlight:** y = 390. Font Be Vietnam Pro ExtraBold, 76px → 58px. Màu #FFFFFF / #FFD633. **Stroke đen 5px. Shadow đen 0px 4px 6px rgba(0,0,0,0.8).**
- **Subtitle:** y = 1490. Font Noto Serif Bold, 54px → 44px. **Stroke đen 4px. Shadow đen 0px 3px 4px rgba(0,0,0,0.8).**
- **Cả Stroke VÀ Shadow đều bắt buộc — thiếu một trong hai là QC FAIL.**
- Text được render **SAU** LUT.

#### 4.4.6. LUT và thông số xuất video

- **LUT:** Action 5, cường độ **35%** (file `Action5-35.cube`).
- **Xuất video:** H.264, **1080x1920**, **30fps** CFR, **15 Mbps** VBR, AAC-LC 44.1kHz stereo, **192–200 kbps**, thời lượng **30–45 giây**.
- **Không dùng:** AI UHD, deblur, optical flow.
- Antigravity phải **thêm đầy đủ** hiệu ứng chuyển cảnh, sound effect, cảnh trám.
- Antigravity **tự kiểm chứng toàn bộ video sau khi render**. Nếu phát hiện lỗi thì **sửa lại trước khi bàn giao** file `final.mp4`.

#### 4.4.7. Nhân vật cố định (Character Lock)

- **Một nhân vật cố định cho MỌI video của kênh** (nhân vật do khách cung cấp lúc setup — xem mục 9). Không đổi nhân vật theo video.
- Nhân vật phải nhất quán trong mọi video: cùng một người, cùng phong cách, cùng đặc điểm nhận dạng.

#### 4.4.8. Cảnh trám trong Antigravity

- Antigravity dùng **cảnh trám** đã gửi (trong thư mục `canh-tram`) để lấp các đoạn cần thiết.
- **Không có cổng tỉ lệ:** chỉ ghi lại tỉ lệ thực tế T/R/A, không FAIL / BLOCK vì tỉ lệ.

### 4.5. Bước 5 — Final-QC v4.1

#### 4.5.1. 6 cổng kiểm tra

Final-QC kiểm tra **6 cổng**:
1. **Hình ảnh** (chất lượng hình, đúng sản phẩm, đúng nhân vật).
2. **Âm thanh** (giọng Voice Studio rõ, không chồng giọng, không còn âm gốc Flow/footage).
3. **Text** (đúng text preset mục 4.4.5 — đủ Stroke + Shadow).
4. **Đồng bộ giọng-hình** (mỗi câu thoại mô tả đúng những gì trên màn hình tại đúng giây đó — kiểm tra bằng ASR có timestamp đối chiếu với khung hình).
5. **Tỉ lệ** (chỉ ghi lại tỉ lệ thực tế, không FAIL vì tỉ lệ).
6. **Drive** (file final và các file kèm đã lưu đúng folder, mở lại được trên Drive).

#### 4.5.2. Quy tắc fix — tối đa 2 lần

- **Tối đa 2 lần fix** cho mỗi video, tính cả các lần fix ở giai đoạn Antigravity.
- Sau 2 lần fix mà vẫn không đạt: báo lỗi, không đăng file chưa kiểm chứng.

#### 4.5.3. Trạng thái QC

- `CHƯA CÓ FINAL` / `ĐANG QC` / `ĐANG FIX (1/2)` / `BLOCKED` / `BÁO LỖI` / `ĐẠT — SẴN SÀNG ĐĂNG`.
- Chỉ video ở trạng thái **ĐẠT — SẴN SÀNG ĐĂNG** mới được đăng.

#### 4.5.4. Lưu file QC và xác minh Drive

- Lưu **phiếu QC (`phieu-qc.md`)**, **kịch bản** (`script.md` + `script-tagged.md`), **file PDP** (`product.md`), **SRT** (`final.srt`), **bảng đồng bộ** (`bang-dong-bo.md`) cạnh file final trong folder slot.
- **Mở lại Drive để xác minh** file final và các file kèm đã lưu đúng.
- **Lưu ý về bitrate âm thanh:** bitrate âm thanh thấp hơn mục tiêu 192–200 kbps là **GHI CHÚ, không phải FAIL**, khi giọng đọc rõ và ASR đầy đủ.
- **Công cụ phiên âm (transcription):** dùng faster-whisper, model `faster-whisper-small` — script tham chiếu `~/workspace/goals/tiktok-shop-videos-with-shopping-cart/hidden_files/check-25-11/transcribe.py`, chạy trong venv `~/workspace/whisper-venv` (chỉ tham chiếu đường dẫn/câu lệnh, không copy script vào skill). Trích audio final ra `final-audio.wav` (ffmpeg, 16kHz mono) rồi chạy script để ra bản chép có timestamp; lưu thành SRT (`final.srt`). **Không dùng lệnh `whisper`**.

---
## 5. TÀI KHOẢN VÀ CÔNG CỤ

### 5.1. Tài khoản Google — chỉ dùng gói Ultra của khách

- **Flow + Antigravity + Gemini + Drive chỉ dùng tài khoản Google gói Ultra của khách.** Không dùng tài khoản Pro cũ, không dùng tài khoản của người khác.
- **Luân phiên đều credit Flow** giữa các tài khoản Ultra của khách (mỗi tài khoản làm một phần số video, chia đều).
- **Antigravity:** dùng **đúng 1 tài khoản** Ultra của khách (tài khoản chính, không luân phiên).
- **Gemini:** tài khoản Ultra của khách (tài khoản chính).
- **Chuyển tài khoản:** chỉ dùng **switch-account, không bao giờ sign out** (đăng xuất rồi đăng nhập lại có thể kích hoạt xác minh trên điện thoại của khách).

### 5.2. Drive

- Mọi file đều lưu vào **folder chính trên Drive** của tài khoản Ultra chính của khách (xem mục 9).
- Cấu trúc folder:
  - Folder chính (do khách đặt tên lúc setup)
    - Folder ngày: `video DD/MM/YYYY` (theo ngày đăng)
      - Folder slot: `video 0h30`, `video 2h30`, ... `video 22h30`
        - `script.md` (kịch bản trơn cho Flow)
        - `script-tagged.md` (kịch bản gắn tag cho Antigravity)
        - Clip Flow: `flow-canh-C1.mp4`, ...
        - Thư mục con `canh-tram/` (cảnh trám `tram-[NN].mp4` + `manifest-tram.md`)
        - `final.mp4`
        - Phiếu QC (`phieu-qc.md`), file PDP (`product.md`), SRT (`final.srt`), bảng đồng bộ (`bang-dong-bo.md`)
- **Không dùng công cụ dòng lệnh Drive** nếu nó đang kết nối với tài khoản khác. Dùng Drive qua trình duyệt.
- **Lưu ý khi tải file từ Drive:** file tải từ Drive đôi khi không lưu xuống đĩa. Cách đã chứng minh hiệu quả: mở bản xem trước của file trong **tab hoàn toàn mới**, rồi bấm "Tải xuống". Kiểm tra file tải về bằng **kích thước chính xác + SHA256 + ffprobe** trước khi dùng.
- **Lưu ý khi upload file lên Drive / TikTok Studio qua trình duyệt:** một browser task **chỉ upload được file đã được cấp rõ ràng qua tham số `files`**. File mà task tự tải về sẽ bị từ chối khi upload lại. Vì vậy khi cần upload, phải cấp bản sao local của file qua `files` trước.

### 5.3. Đăng nhập Google bằng mã 2FA (Authenticator)

- **Không bao giờ** dùng xác minh bằng thiết bị ("Verify it's you" — bấm Yes trên điện thoại của khách).
- **Không dùng** mã qua email, không dùng mã qua SMS.
- **Chỉ dùng:** "Try another way" → **Google Authenticator** → vào trang tạo mã TOTP (`2fa.live`), dán **mã bí mật 2FA (2FA secret)** của tài khoản đó, lấy mã 6 số.
- **Không bao giờ thử đăng nhập mới trên trình duyệt chưa có session** — Google sẽ tự động gửi yêu cầu xác minh lên điện thoại của khách. Chỉ dùng trình duyệt **đã có sẵn session** đăng nhập.
- Nếu Google **không hiện lựa chọn Authenticator** thì **DỪNG LẠI và báo cáo**, không thử cách khác.
- Mã bí mật 2FA là thông tin nhạy cảm: **chỉ dùng tạm thời lúc đăng nhập, không ghi lại, không lưu trữ, không lặp lại**.

### 5.4. Đăng nhập TikTok

- **Đăng nhập TikTok do khách tự làm** qua trình duyệt (takeover) — agent tự đăng nhập có thể kích hoạt xác minh trên điện thoại / khóa tài khoản.
- Khi cần đăng nhập TikTok cho agent: xin khách **tài khoản + mật khẩu**, sau khi đăng nhập thì khách **gửi mã xác thực**, agent **nhập mã xác thực vào** để đăng nhập.

### 5.5. Xử lý CAPTCHA

- **Trình duyệt thường tự vượt qua được CAPTCHA** (với đủ nỗ lực) — để trình duyệt tự xử lý trước; khi trình duyệt đang xử lý CAPTCHA thì bảo trình duyệt tiếp tục tự xử lý.
- Chỉ nhờ khách giải CAPTCHA khi **đã thử mọi cách mà trình duyệt vẫn không qua được**: báo khách, đề nghị khách **tự giải CAPTCHA bằng trình duyệt live** (khách cầm trình duyệt, giải CAPTCHA, rồi trả lại cho agent tiếp tục từ chỗ dừng).
- **Không đề nghị khách giải CAPTCHA cho:** công việc chạy theo lịch, công việc tự động chạy nền, công việc do web artifact khởi động — các công việc này không có khách ở đó để giải.
- Khi trang web từ chối agent AI: báo khách là trang đó không cho phép, dùng phương án thay thế (nếu có), hoặc đề nghị khách tự làm bằng trình duyệt live.

---

## 6. QUY TẮC AN TOÀN VÀ CHÍNH SÁCH (ÁP DỤNG CHO MỌI VIDEO)

### 6.1. An toàn tài khoản là trên hết

- **An toàn tài khoản trên cả hoa hồng / doanh thu / lượt xem / số lượng video.**
- Xác minh sản phẩm còn đang bán + còn đủ điều kiện affiliate **trước khi khóa** sản phẩm.
- Chỉ dùng nhạc có bản quyền thương mại (nhạc trong thư viện TikTok Studio).
- Nếu một câu hỏi về chính sách **không được giải quyết bằng quy tắc đã lưu**, kiểm tra **trang chính sách chính thức của TikTok / TikTok Shop (Việt Nam) trước**. Nếu không xác minh được tính tuân thủ thì **KHÔNG ĐĂNG**.
- Hành động trong phạm vi đã được cấp phép, không hỏi lại những gì đã được duyệt. Chỉ liên hệ khách khi thật sự cần. Một video lỗi **không dừng** các video khác. Lưu trạng thái theo từng giai đoạn để tiếp tục được.

### 6.2. Chống vi phạm (anti-violation) — áp dụng cho kịch bản, hình ảnh và video

- Sản phẩm trên màn hình phải là **đúng y hệt sản phẩm đã gắn link** (cùng loại, cùng màu, cùng mẫu).
- Chỉ nói tính năng **có trong trang sản phẩm của shop, đúng từng chữ**. Không bịa tính năng.
- **Không dùng từ tuyệt đối:** "cực kỳ", "số 1", "100%", "tốt nhất", "cam kết", ...
- **Không dùng sản phẩm trông như hàng giả.**
- **Cấm cụ thể — tai nghe A10 PRO:** tai nghe A10 PRO (Product ID `1731387361587463422`) đã bị phạt hàng giả — **không dùng lại** nếu chưa có phê duyệt của khách + bằng chứng rủi ro.
- **Không dùng vật nguy hiểm** (dao, lưỡi sắc, vật sắc nhọn, vũ khí, lửa), nhất là cận cảnh.
- **Không dùng mặt thật / giọng thật / trẻ em.**
- **Đồng bộ giọng-hình (A/V sync):** mỗi câu thoại phải mô tả **đúng những gì đang diễn ra trên màn hình tại đúng giây đó**. Kiểm tra bằng ASR có timestamp đối chiếu với khung hình trước khi bàn giao final.

### 6.3. Quy tắc giá che — MASKED (bắt buộc cho voice, text trên màn hình và caption)

- **Không bao giờ viết giá chính xác** trong voice, text trên màn hình, caption.
- Giá **70.000–99.000₫**: chỉ nói **"vài chục nghìn"** / **"mấy chục nghìn"**, **không con số**.
- Giá khác: **chữ số đầu + "x" / "xx"**:
  - 178.000₫ → **"chỉ 1xx cá"**
  - 56.000₫ → **"5x cá"**
  - 234.000₫ → **"2xx cá"**
- **Cấm:** "chỉ còn hơn / chỉ hơn / còn hơn + số", "chưa đến XXX cá" với XXX là số cụ thể.
- Dạng che là **gợi ý khoảng giá**, không phải số cụ thể trên trang sản phẩm.
- **Kiểm tra lại giá live ngay trước khi đăng.** Nếu dạng che trong video/caption **không còn đúng** với giá live thì **bỏ dòng giá đó**.
- Mọi claim khác (tính năng, độ phủ, cách dùng, rating, số lượng đã bán) phải **xuất hiện đúng từng chữ trên trang sản phẩm**.

---

## 7. THÔNG BÁO SAU KHI ĐĂNG

- Sau khi **mỗi video đã đăng và đã xác minh link bài đăng tồn tại**, nhắn **ĐÚNG MỘT DÒNG** theo mẫu:
  > Mình đã đăng video khung giờ [X], sản phẩm là [Y] — [Link video].
  (Ghi khung giờ **kế hoạch** kể cả khi đăng muộn.)
- **Không gửi** thêm báo cáo quá trình, thông số, kịch bản, footage, credit hay kết quả QC trong chat. Dữ liệu chi tiết đã lưu theo Final-QC. Báo cáo chi tiết chỉ khi được hỏi hoặc khi có sự cố quan trọng.
- **Quy tắc ban đêm (0h–5h):** nếu không có lỗi thì **không nhắn**, chỉ nhắn khi có lỗi.
- **Không gửi thông báo** nếu video mới chỉ được lên lịch hoặc chưa xác minh được link bài đăng.

---

## 8. CHECKLIST TRƯỚC KHI BẮT ĐẦU SẢN XUẤT (MỖI NGÀY)

- [ ] Đã xác định đúng ngày đăng (folder ngày `video DD/MM/YYYY`).
- [ ] Đã có danh sách 10 sản phẩm cho 10 slot (đã qua bộ lọc cứng, đã xác minh còn bán + đủ điều kiện affiliate).
- [ ] Đã xác định slot Gen Z (0h30, 2h30) và slot Home & Living (8 slot còn lại).
- [ ] Đã xác định slot Event (8h30, 11h30, 18h30, 22h30) theo sự kiện/mùa hiện tại.
- [ ] Tài khoản Google Ultra của khách đã đăng nhập (session còn sống, không cần đăng nhập mới).
- [ ] Folder ngày và 10 folder slot đã tạo trên Drive.
- [ ] Voice Studio sẽ được **cài trong conversation Antigravity mới của video này** (mỗi video 1 conversation mới — xem mục 4.4.1; Voice Studio phải cài lại trong conversation đó, không dùng trạng thái "đã sẵn sàng" từ conversation cũ).

## 9. THÔNG TIN CẦN LẤY TỪ KHÁCH LÚC SETUP (KHÔNG CÓ SẴN TRONG SKILL NÀY)

Bộ skill này **không chứa bất kỳ thông tin tài khoản nào**. Trước khi chạy workflow, agent phải lấy các thông tin sau từ khách (lúc setup môi trường làm việc). **Không dùng thông tin tài khoản của bất kỳ ai khác.**

| # | Thông tin cần lấy | Dùng để làm gì |
|---|---|---|
| 1 | **Kênh TikTok của khách** (tên kênh) | Đăng video, gắn giỏ hàng, kiểm tra Showcase |
| 2 | **Tài khoản Google Ultra của khách** (có thể 1 hoặc 2 tài khoản) | Làm Flow, Antigravity, Gemini, Drive. Nếu có 2 tài khoản thì luân phiên đều credit Flow; Antigravity dùng đúng 1 tài khoản (tài khoản chính, không luân phiên); Gemini dùng tài khoản chính |
| 3 | **Voice clone của kênh** (ID và tên voice trong Voice Studio) | Voice Studio đọc giọng cho mọi video |
| 4 | **Bộ ảnh nhân vật cố định của kênh** | Nhân vật xuất hiện trong mọi video (Character Lock) |
| 5 | **Folder chính trên Drive** (tên folder) | Chứa toàn bộ folder ngày và folder slot |

**Quy tắc bảo mật:**
- **Không bao giờ** ghi lại, lưu trữ hay lặp lại mật khẩu, mã bí mật 2FA, mã xác thực của khách.
- Mật khẩu và mã xác thực chỉ dùng **tạm thời lúc đăng nhập**, qua luồng nhập liệu an toàn (Secure Vault / trình duyệt), rồi bỏ.
- **Không copy** thông tin tài khoản của khách này sang kênh / khách khác.

## 10. CHECKLIST SAU KHI SẢN XUẤT XONG MỖI VIDEO

- [ ] Kịch bản trơn (`script.md`) và kịch bản gắn tag (`script-tagged.md`) đã lưu ở folder slot.
- [ ] Kịch bản không có giá chính xác; nếu nhắc giá chỉ ở dạng che (mục 6.3).
- [ ] Clip Flow (`flow-canh-C*.mp4`) đã đủ theo số cảnh trong kịch bản.
- [ ] Cảnh trám (`tram-[NN].mp4` + `manifest-tram.md`) đã lưu trong `canh-tram/`.
- [ ] Video dựng trong conversation Antigravity **riêng** của video đó (không dùng chung conversation).
- [ ] Voice Studio đã cài và health OK **trước khi dựng** (health "ok" + models_ready true).
- [ ] Giọng đọc là voice clone của kênh, một giọng duy nhất, không còn âm gốc Flow/footage.
- [ ] Text đủ Stroke + Shadow, LUT Action 5 35%, đúng thông số xuất (1080x1920, 30fps, 15 Mbps, AAC 192–200 kbps, 30–45s).
- [ ] Final-QC v4.1 **ĐẠT — SẴN SÀNG ĐĂNG**.
- [ ] `final.mp4` + phiếu QC (`phieu-qc.md`) + kịch bản + PDP (`product.md`) + SRT (`final.srt`) + bảng đồng bộ (`bang-dong-bo.md`) đã lưu trong folder slot và **mở lại Drive xác minh được**.

---

*Bộ skill này theo workflow mới nhất (cập nhật 07/12/2026). Workflow cũ không đưa vào. Bộ skill không chứa bất kỳ thông tin tài khoản nào. Khi có quy tắc mới, cập nhật cả bộ skill này và workflow.*

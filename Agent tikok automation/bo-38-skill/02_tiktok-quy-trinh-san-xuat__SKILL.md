---
name: tiktok-quy-trinh-san-xuat
description: Quy trình sản xuất video TikTok Shop đầy đủ và chi tiết nhất — từ chọn sản phẩm, viết kịch bản bằng Gemini, làm clip bằng Google Flow, dựng bằng Antigravity (Voice Studio + Remotion + Editfortiktok), đến Final-QC v4.1. Bao gồm mọi lưu ý, prompt nguyên văn, preset text, thông số xuất video và checklist.
---

# SKILL: QUY TRÌNH SẢN XUẤT VIDEO TIKTOK SHOP (LÀM VIDEO)

> **Phạm vi:** Bộ skill này chỉ bao quát **quy trình sản xuất** — làm video từ đầu đến khi **đạt Final-QC, sẵn sàng đăng**. Gồm đúng 5 bước: (1) Chọn sản phẩm, (2) Viết kịch bản bằng Gemini, (3) Google Flow làm clip, (4) Antigravity dựng video, (5) Final-QC v4.1.
>
> **Không bao gồm:** lịch đăng chi tiết (xem skill lịch đăng), quy trình đăng bài trên TikTok Studio (caption, hashtag, nhạc nền, giỏ hàng — skill riêng), phương pháp chọn sản phẩm win chi tiết (GMV Max, biểu đồ đơn — skill riêng).
>
> **KHÔNG CÓ THÔNG TIN TÀI KHOẢN TRONG SKILL NÀY:** Bộ skill này **không chứa bất kỳ thông tin tài khoản nào** — không tên kênh TikTok, không email/tên tài khoản Google, không mật khẩu, không mã bí mật, không ID voice clone, không tên file nhân vật, không ID/tên folder Drive. Mọi thông tin tài khoản đều do **khách cung cấp lúc setup** (xem mục 9). Khi dùng skill này, agent dùng tài khoản của chính khách đó, không dùng tài khoản của ai khác.

---

## 1. TỔNG QUAN — QUY TRÌNH SẢN XUẤT LÀ GÌ

### 1.1. Định nghĩa

- **Sản xuất** = làm ra một video hoàn chỉnh, đã qua kiểm tra chất lượng, sẵn sàng đăng lên TikTok.
- Một video được coi là **sản xuất xong** khi và chỉ khi nó ở trạng thái **Final-QC: ĐẠT — SẴN SÀNG ĐĂNG**.
- Sản xuất **không bao gồm** việc đăng bài lên TikTok. Đăng bài là bước riêng, làm sau khi sản xuất xong.

### 1.2. 5 bước — không bỏ bước, không đảo thứ tự

| Bước | Tên bước | Công cụ chính | Kết quả của bước |
|---|---|---|---|
| 1 | **Chọn sản phẩm** | TikTok Shop / skill chọn sản phẩm | Sản phẩm đã khóa + đầy đủ thông tin sản phẩm |
| 2 | **Viết kịch bản bằng Gemini** | Gemini | `script.md` (trơn) + `script-tagged.md` (gắn tag cảm xúc) |
| 3 | **Google Flow làm clip** | Google Flow | Clip theo kịch bản (`flow-canh-C*.mp4`) + cảnh trám (`tram-*.mp4`) |
| 4 | **Antigravity dựng video** | Antigravity (Voice Studio + Remotion + Editfortiktok) | `final.mp4` |
| 5 | **Final-QC v4.1** | QC thủ công + script hỗ trợ | Trạng thái **ĐẠT — SẴN SÀNG ĐĂNG** (hoặc fix / báo lỗi) |

### 1.3. Nguyên tắc xuyên suốt (áp dụng cho cả 5 bước)

- **Chất lượng trên lịch trình.** Không hạ chất lượng để kịp giờ. Muộn thì đăng muộn sau khi QC đạt.
- **An toàn tài khoản trên hết** — trên cả hoa hồng, doanh thu, lượt xem, số lượng video.
- **Mỗi video phải có hook / góc / demo thật sự khác nhau**, kể cả khi cùng một sản phẩm. **Không bao giờ đăng lại** video cũ.
- **Một video bị lỗi không làm ảnh hưởng các video khác.** Tiếp tục làm các video còn lại.
- **Lưu trạng thái theo từng giai đoạn** để có thể tiếp tục từ chỗ dừng nếu bị gián đoạn.
- **Hành động trong phạm vi đã được cấp phép**, không hỏi lại những gì đã được duyệt. Chỉ liên hệ khách khi thật sự cần.

---

## 2. TRƯỚC KHI BẮT ĐẦU SẢN XUẤT — CHUẨN BỊ

### 2.1. Lịch sản xuất

- Sản xuất **bắt đầu lúc 23h00 hôm trước** (giờ Asia/Ho_Chi_Minh).
- Làm đủ **10 video của ngày hôm sau** trong một ca sản xuất.
- Làm theo **thứ tự slot**: **0h30 làm trước**, rồi đến 2h30, 6h30, 8h30, 11h30, 13h, 15h30, 18h30, 20h30, 22h30.
- **0h30 + 2h30: sản phẩm Gen Z** (sản phẩm Gen Z thật sự mua, không nhất thiết Home & Living). **8 slot còn lại: Home & Living.**
- **Cửa sổ Event (8h30, 11h30, 18h30, 22h30):** slot Event phải theo sự kiện/mùa sắp tới (ví dụ Giáng sinh → sản phẩm Giáng sinh). Quét lịch Việt Nam **60 ngày tới mỗi ngày**; nghiên cứu trước **30–45 ngày** (Tết: **45–60 ngày**); thử trước **14–28 ngày**. **Không bịa Event.** Nếu không có Event phù hợp thì dùng nhu cầu theo mùa / dọn nhà / mega sale / chiến dịch có lợi đã xác minh; nếu vẫn không có thì báo slot trống và đề xuất thay bằng slot Tối ưu hoa hồng.
- Folder ngày trên Drive đặt theo **ngày đăng**, dạng `video DD/MM/YYYY`. Folder con đặt theo slot: `video 0h30`, `video 2h30`, ... `video 22h30`.

### 2.2. Checklist chuẩn bị (làm trước 23h00)

- [ ] Đã có danh sách 10 sản phẩm cho 10 slot (đã qua bộ lọc cứng, đã xác minh còn bán + đủ điều kiện affiliate).
- [ ] Đã tải hình ảnh thật của từng sản phẩm trong 10 sản phẩm (nhiều góc độ nếu có — ảnh PDP/listing, ảnh chi tiết, ảnh góc khác nhau), tối thiểu **ÍT NHẤT 1 ảnh/sản phẩm**, để ném vào Flow làm ảnh tham chiếu (xem mục 5.1 + skill Làm video bằng Flow mục 4.2.1). Sản phẩm nào không có ảnh nào dùng được thì slot đó báo trống / CHỜ ẢNH, không làm video đó.
- [ ] Đã xác định slot Gen Z (0h30, 2h30) và slot Home & Living (8 slot còn lại).
- [ ] Đã xác định slot Event (8h30, 11h30, 18h30, 22h30) theo sự kiện/mùa hiện tại.
- [ ] Tài khoản Google Ultra của khách đã đăng nhập (session còn sống, không cần đăng nhập mới).
- [ ] Folder ngày và 10 folder slot đã tạo trên Drive.
- [ ] Voice Studio sẽ được **cài trong conversation Antigravity mới của video này** (mỗi video 1 conversation mới — xem mục 6.1; Voice Studio phải cài lại trong conversation đó, không dùng trạng thái "đã sẵn sàng" từ conversation cũ).
- [ ] Đã có bộ ảnh nhân vật cố định của kênh và voice clone của kênh (do khách cung cấp).

### 2.3. Tài khoản và công cụ

- **Chỉ dùng tài khoản Google gói Ultra của khách** cho Flow, Antigravity, Gemini, Drive. Không dùng tài khoản Pro cũ, không dùng tài khoản của người khác.
- **Luân phiên đều credit Flow** giữa các tài khoản Ultra của khách.
- **Antigravity dùng đúng 1 tài khoản** (tài khoản Ultra chính của khách, không luân phiên). **Gemini** dùng tài khoản Ultra chính của khách.
- **Chuyển tài khoản:** chỉ dùng **switch-account, không bao giờ sign out** (đăng xuất rồi đăng nhập lại có thể kích hoạt xác minh trên điện thoại của khách).
- **Đăng nhập Google:** chỉ dùng **Google Authenticator** (mã 2FA, trang tạo mã TOTP là `2fa.live`). Không bao giờ dùng xác minh bằng thiết bị (bấm Yes trên điện thoại), không dùng mã qua email, không dùng mã qua SMS. Không bao giờ thử đăng nhập mới trên trình duyệt chưa có session.
- **Đăng nhập TikTok:** do **khách tự làm** qua trình duyệt (takeover). Agent tự đăng nhập có thể kích hoạt xác minh / khóa tài khoản.

### 2.4. Cấu trúc folder cho một video (trên Drive)

```
Folder ngày: video DD/MM/YYYY/
└── Folder slot: video [giờ]/
    ├── script.md                  ← Kịch bản TRƠN (cho Flow)
    ├── script-tagged.md           ← Kịch bản GẮN TAG cảm xúc (cho Antigravity)
    ├── flow-canh-C1.mp4           ← Clip Flow theo cảnh 1
    ├── flow-canh-C2.mp4           ← Clip Flow theo cảnh 2
    ├── ...                        ← Clip Flow theo các cảnh còn lại
    ├── canh-tram/                 ← Thư mục cảnh trám
    │   ├── tram-01.mp4
    │   ├── tram-02.mp4
    │   ├── ...
    │   └── manifest-tram.md       ← Liệt kê các cảnh trám
    ├── final.mp4                  ← Video cuối sau khi Antigravity dựng
    ├── phieu-qc.md                ← Phiếu Final-QC
    ├── product.md                 ← Thông tin trang sản phẩm (PDP)
    ├── final.srt                  ← Phụ đề (SRT từ ASR có timestamp)
    └── bang-dong-bo.md            ← Bảng đồng bộ giọng-hình
```

### 2.5. Tuần winner (review Chủ nhật 00:00)

- **Chủ nhật 00:00** xem lại video tuần trước, chọn sản phẩm của video có **NHIỀU ĐƠN NHẤT** (số đơn đã xác minh).
- Tuần sau làm **5 video về đúng sản phẩm đó**, rải ngẫu nhiên, **tối đa 1 video/ngày**, nằm **trong 10 video/ngày** (không làm thêm ngoài 10 video).
- Nếu tuần trước **không có đơn nào được xác minh thì KHÔNG CÓ WINNER** — tuần sau chạy bình thường, không ép chọn sản phẩm winner.
- Đã ghi nhận: tuần 29/11–05/12 **KHÔNG CÓ WINNER** (không có đơn nào được xác minh) nên tuần 07–13/12 chạy bình thường.

### 2.6. Quét sự kiện / chiến dịch TikTok Shop hằng ngày

- Quét sự kiện/chiến dịch TikTok Shop **hằng ngày**; chỉ tham gia chiến dịch có lợi cho công việc.
- Trước khi tham gia phải xác minh: quyền tham gia, SKU đủ điều kiện, hạn chót, hoa hồng, điều kiện nội dung.

---

## 3. BƯỚC 1 — CHỌN SẢN PHẨM

### 3.1. Mục đích

- Chọn đúng sản phẩm cho slot đó, khóa sản phẩm lại, thu thập đầy đủ thông tin để viết kịch bản.

### 3.2. Bộ lọc cứng — bắt buộc, không hạ chuẩn

Áp dụng cho **mọi** slot, mọi sản phẩm:

| Tiêu chí | Yêu cầu |
|---|---|
| Điểm sản phẩm (nếu có hiển thị) | **≥ 4.5** |
| Rating (nếu không có điểm sản phẩm) | **≥ 4.5 sao** |
| Shop | **≥ 4.7 sao** trong mọi trường hợp |
| Hoa hồng | **≥ 5%** (ưu tiên ≥ 12% hoặc ≥ 10.000₫/đơn) |
| Giá | Ưu tiên 39–199k (nhất là 49–129k) |

- **Nếu không có sản phẩm đạt chuẩn thì báo slot trống / CHỜ XÁC MINH.** Không chọn sản phẩm cao nhất làm thay thế. Không bao giờ hạ chuẩn.
- **Thiếu dữ liệu bắt buộc = CHỜ XÁC MINH.** Không đoán, không ước lượng.

### 3.3. Xác minh trước khi khóa sản phẩm

Trước khi khóa sản phẩm để viết kịch bản, **phải xác minh**:
- [ ] Sản phẩm **còn đang bán** (còn hàng, trạng thái đang hoạt động).
- [ ] Sản phẩm **còn đủ điều kiện làm affiliate** (còn gắn được giỏ hàng, còn hoa hồng).
- [ ] Sản phẩm **đã có trong Showcase** của kênh, hoặc khách sẽ thêm vào Showcase trước khi đăng (xem lưu ý ở mục 3.5).

### 3.4. Loại trừ — không chọn sản phẩm vi phạm

**Không chọn** sản phẩm thuộc bất kỳ loại nào sau đây:
- Hàng nhái / trông như hàng giả / hàng vi phạm thương hiệu.
- **Cấm cụ thể — tai nghe A10 PRO:** tai nghe A10 PRO (Product ID `1731387361587463422`) đã bị phạt hàng giả — **không dùng lại** nếu chưa có phê duyệt của khách + bằng chứng rủi ro.
- Sản phẩm có nguy cơ vi phạm chính sách TikTok / TikTok Shop.
- SKU mồi giá (giá hiển thị thấp bất thường để câu click, giá thật khác xa).
- Shop có nhiều lỗi nghiêm trọng lặp lại, shop không đáng tin, shop giao hàng kém.
- Sản phẩm hết hàng, không đủ tồn kho.
- Sản phẩm có vật nguy hiểm (dao, lưỡi sắc, vũ khí, lửa) — nhất là khi video sẽ quay cận cảnh vật đó.

### 3.5. Lưu ý quan trọng về Showcase

- **TikTok Studio trên web KHÔNG thêm được sản phẩm MỚI vào Showcase.** Studio web chỉ tìm được sản phẩm đã có sẵn trong Showcase.
- Vì vậy: nếu sản phẩm chưa có trong Showcase, **khách phải thêm sản phẩm vào Showcase bằng app TikTok trên điện thoại TRƯỚC KHI đăng**.
- Sản xuất vẫn làm bình thường, nhưng video đó **không đăng được** cho đến khi sản phẩm đã có trong Showcase.

### 3.6. Thu thập thông tin sản phẩm

Thu thập đầy đủ để đưa vào bước viết kịch bản:
- Tên sản phẩm (đúng từng chữ trên trang sản phẩm).
- Giá live hiện tại (để tính dạng giá che — xem mục 8.3).
- Tính năng sản phẩm (chỉ lấy tính năng **có trong trang sản phẩm, đúng từng chữ** — không bịa).
- Hình ảnh sản phẩm (ảnh chính, ảnh các góc, ảnh SKU).
- Rating, số lượng đã bán, tên shop, rating shop, hoa hồng.
- Lưu file PDP (thông tin trang sản phẩm) vào folder slot.

---
## 4. BƯỚC 2 — VIẾT KỊCH BẢN BẰNG GEMINI

### 4.1. Tài khoản và model

- Dùng **Gemini** trên tài khoản Google **Ultra của khách** (tài khoản chính).
- Model: **Hydrogen High** (kiểm tra lại tên model lúc chạy — có thể hiển thị là "Gemini 4 Hydrogen High", cùng một model).
- **Một phiên chat / một video** — mở phiên chat Gemini mới cho mỗi video, không dùng chung phiên cho nhiều sản phẩm (dùng chung sẽ lẫn context, Gemini viết nhầm sản phẩm).
- **Không dùng ChatGPT** để viết kịch bản.

### 4.2. Prompt v3 — Viết kịch bản (gửi đúng nguyên văn)

**Chuẩn bị trước khi gửi prompt:**
- Mở **phiên chat Gemini MỚI** cho video này (một phiên / một video — xem mục 4.1).
- Gửi **hình ảnh sản phẩm** vào chat Gemini.
- Gửi **thông tin sản phẩm** đã thu thập ở Bước 1 (tên, tính năng, giá, rating, shop, hoa hồng).

**Gửi prompt này đúng nguyên văn — prompt v3 đã gồm guardrail giá ở đoạn 2, gửi cùng một lần:**

```
Hình ảnh sp và thông tin sản phẩm đã gửi. Dựa vào thông tin sản phẩm, hãy dùng skill @humanizer viết cho tôi kịch bản tầm 40s theo phương pháp AIDA, ngôn ngữ phải tự nhiên (tránh tạo cảm giác mình đang bán hàng lùa khách) và thực tế đánh trúng nỗi đau khách hàng. Kịch bản phải có hook thật mạnh để thu hút người xem nhé. (kiểu những hành động bất ngờ, hay giật gân, la hét,....) Viết nguyên voice thôi nhưng voice, ko cần những thứ rườm rà khác.

Nếu kịch bản nhắc đến giá, CHỈ dùng dạng CHE (masked): giá 70.000–99.000₫ nói 'vài chục nghìn' / 'mấy chục nghìn' (không con số); giá khác dùng chữ số đầu + 'x'/'xx' — ví dụ 178.000₫ → 'chỉ 1xx cá', 56.000₫ → '5x cá', 234.000₫ → '2xx cá'. TUYỆT ĐỐI KHÔNG viết giá chính xác, không 'chỉ còn hơn/chỉ hơn/còn hơn + số', không 'chưa đến XXX cá' với XXX cụ thể.
```

**Yêu cầu về kịch bản:**
- Thời lượng: **tầm 40 giây** (voice đọc).
- Phương pháp: **AIDA** (Attention – Interest – Desire – Action).
- Ngôn ngữ: **tự nhiên**, không tạo cảm giác đang bán hàng lùa khách. Thực tế, **đánh trúng nỗi đau thật của khách hàng**.
- Hook: **thật mạnh** để thu hút người xem ngay từ giây đầu — kiểu hành động bất ngờ, giật gân, la hét, ...
- Chỉ viết **nguyên voice** (lời thoại), không cần những thứ rườm rà khác (không mô tả cảnh, không ghi chú đạo diễn, không tiêu đề).

### 4.3. Price guardrail — quy tắc giá trong kịch bản (BẮT BUỘC)

Guardrail giá là **đoạn 2 của prompt v3** (mục 4.2) — gửi **CÙNG prompt v3 trong một lần gửi**. **Không** gửi prompt v3 trước rồi nhắc guardrail riêng sau.

- Nếu kịch bản nhắc giá thì **chỉ dùng dạng giá che** (xem mục 8.3): **không viết giá chính xác**; giá 70.000–99.000₫ nói "vài chục nghìn" / "mấy chục nghìn" (không con số); giá khác dùng chữ số đầu + "x"/"xx" (178.000₫ → "chỉ 1xx cá"). Dạng che chứa chữ số đầu (ví dụ "1" trong "1xx cá") nên yêu cầu đúng là **không có giá chính xác** — không phải cấm mọi chữ số trong câu nhắc giá.
- **Không áp thêm giới hạn nào khác lên Gemini** ngoài guardrail giá. Không giới hạn độ dài câu, không giới hạn từ ngữ, không giới hạn phong cách — chỉ cấm giá chính xác.

### 4.4. Prompt #2 — Thêm lệnh cảm xúc Voice Studio (gửi sau khi có kịch bản, cùng chat)

**Thời điểm:** sau khi Gemini viết xong kịch bản (bản trơn), gửi prompt này **đúng nguyên văn**, trong **cùng chat** với Gemini:

> Đây là bộ lệnh cảm xúc của voice studio. Hãy xem xét và thêm những câu lệnh cảm xúc này vào kịch bản cho tôi sao cho lôi cuốn và giật gân và có độ hook mạnh.

**Mục đích:** Gemini thêm các lệnh cảm xúc vào kịch bản để giọng đọc (Voice Studio) có nhấn nhá, ngắt nghỉ, tốc độ phù hợp, lôi cuốn và giật gân, hook mạnh.

### 4.5. Bộ lệnh cảm xúc Voice Studio (được phép dùng)

| Lệnh | Cách dùng | Ví dụ |
|---|---|---|
| `[pause]` | Ngắt nghỉ ngắn | `... [pause] rồi thì sao?` |
| `[pause 500ms]` | Ngắt nghỉ 500 mili giây | `Chờ đã. [pause 500ms] Nhìn này.` |
| `[pause 1.5s]` | Ngắt nghỉ 1.5 giây | `Và kết quả là... [pause 1.5s] không thể tin được.` |
| `[emphasis]...[/emphasis]` | Nhấn mạnh cả cụm từ bên trong | `[emphasis]Chỉ hôm nay thôi[/emphasis]` |
| `[slow]...[/slow]` | Đọc chậm đoạn bên trong | `[slow]Nghe kỹ này[/slow]` |
| `[fast]...[/fast]` | Đọc nhanh đoạn bên trong | `[fast]Nhanh tay lên[/fast]` |
| `[laughter]` | Tiếng cười | `... [laughter]` |
| `[sigh]` | Tiếng thở dài | `... [sigh] mệt thật sự.` |

**Nhịp bằng dấu câu:**
- `...` tạo hồi hộp, chờ đợi.
- `!` tạo năng lượng, cao trào.
- Xuống dòng = lấy hơi (ngắt câu tự nhiên).

**CẤM TUYỆT ĐỐI:**
- **Không dùng tag kiểu ElevenLabs** (`[excited]`, `[whispers]`, `[happy]`, `[sad]`, `[angry]`, ...) — các tag đó sẽ bị Voice Studio **đọc thành lời** (đọc luôn chữ "excited" ra tiếng).
- **Không dùng tag SSML** dạng XML (`<prosody>`, `<break>`, `<emphasis>`, ...).

### 4.6. Lưu kịch bản — 2 file (bắt buộc)

| File | Nội dung | Gửi cho | Vị trí lưu |
|---|---|---|---|
| `script.md` | Kịch bản **TRƠN** (không có tag cảm xúc) | **Google Flow** (Bước 3) | Thư mục gốc của folder slot |
| `script-tagged.md` | Kịch bản **ĐÃ GẮN TAG** cảm xúc (sau prompt #2) | **Antigravity** (Bước 4) | Thư mục gốc của folder slot |

- Cả 2 file đều lưu ở **thư mục gốc của folder slot** trên Drive.
- **Không được nhầm:** Flow chỉ nhận bản trơn, Antigravity chỉ nhận bản gắn tag.

### 4.7. Lưu ý khi viết kịch bản (tất cả các lưu ý của khách)

1. **Hook phải tuân thủ quy tắc chống vi phạm** (mục 8.2): hook giật gân nhưng không được dùng từ tuyệt đối, không bịa tính năng, không nói sai sự thật về sản phẩm.
2. **Mỗi câu thoại phải mô tả đúng những gì sẽ xuất hiện trên màn hình tại đúng giây đó** (đồng bộ giọng-hình — xem mục 8.4). Kịch bản viết câu nào thì hình ảnh ở giây đó phải thể hiện đúng câu đó.
3. **Chỉ nói tính năng có trong trang sản phẩm, đúng từng chữ.** Không bịa tính năng, không phóng đại.
4. **Không viết giá chính xác vào kịch bản** (price guardrail — mục 4.3). Nếu nhắc giá chỉ dùng dạng giá che.
5. **Không giới hạn Gemini** ngoài guardrail giá — để Gemini tự do viết hook mạnh, ngôn ngữ tự nhiên.
6. **Kịch bản phải thực tế, đánh trúng nỗi đau thật của khách hàng** — không viết chung chung, không viết kiểu quảng cáo sáo rỗng.
7. **Voice only** — kịch bản chỉ gồm lời thoại, không mô tả cảnh, không ghi chú.

---
## 5. BƯỚC 3 — GOOGLE FLOW LÀM CLIP

### 5.1. Flow tạo 100% clip theo kịch bản

- **Google Flow** tạo **100% clip theo kịch bản** — clip cho từng cảnh trong kịch bản.
- **Số clip = số cảnh suy ra từ kịch bản.** Không ép buộc phải là 8 cảnh. Kịch bản có bao nhiêu cảnh thì Flow làm bấy nhiêu clip.
- **Clip của Flow: không thoại, không lip-sync.** Chỉ có âm thanh sản phẩm / hành động / môi trường (tiếng mở hộp, tiếng nước chảy, tiếng bước chân, ...).
- **Không dùng Muse AI để tạo video** — đã bị chặn HTTP 403 (`video_not_available`), kéo dài, không dùng nữa.
- **Luân phiên đều credit Flow** giữa các tài khoản Ultra của khách (mỗi tài khoản làm một phần số video, chia đều).
- Đặt tên clip theo dạng `flow-canh-C1.mp4`, `flow-canh-C2.mp4`, ... theo số thứ tự cảnh.
- Lưu clip Flow ở **thư mục gốc của folder slot**.

**ẢNH THAM CHIẾU SẢN PHẨM (quy tắc mới 08/12, BẮT BUỘC — vì nhiều video làm ra sản phẩm trên video không giống sản phẩm trên hình ảnh listing):** Trước khi chạy Flow, TẢI HÌNH ẢNH THẬT của sản phẩm về (nhiều góc độ nếu có — ảnh PDP/listing, ảnh chi tiết, ảnh góc khác nhau) và NÉM các ảnh đó vào Flow cùng với ảnh nhân vật, để sản phẩm tạo ra trong video giống đúng sản phẩm thật — giống hệt cách ném ảnh nhân vật vào để giữ nhân vật cố định. Tối thiểu phải có **ÍT NHẤT 1 hình ảnh sản phẩm** cho mỗi video. Nếu một sản phẩm không có ảnh nào dùng được thì **KHÔNG LÀM video đó, báo lại slot trống / CHỜ ẢNH**. Chi tiết cách chuẩn bị ảnh: xem skill Làm video bằng Flow mục 4.2 và 4.2.1. Áp dụng cho mọi video từ ca sản xuất 23h ngày 08/12 (cho ngày 09/12) trở đi. Video đã làm xong trước đó thì để nguyên, không làm lại trừ khi user yêu cầu.

### 5.2. Cảnh trám (filler) — làm đồng thời với Flow

- **Đồng thời** với việc Flow làm clip, tìm thêm **nhiều cảnh trám** (filler) trên mạng.
- **Tiêu chí cảnh trám:**
  - **Sản phẩm hiện rõ trong khung hình** (người xem nhìn là thấy sản phẩm).
  - **Ít người** trong khung hình (tốt nhất là không có người, hoặc chỉ có tay / một phần cơ thể).
- **Số lượng:** tìm **nhiều** cảnh trám (càng nhiều càng tốt) để Antigravity có đủ素材 lựa chọn.
- **Lưu trữ:**
  - Thư mục con `canh-tram/` trong folder slot.
  - Đặt tên `tram-[NN].mp4` (ví dụ `tram-01.mp4`, `tram-02.mp4`, ...).
  - Kèm file `manifest-tram.md` liệt kê tất cả các cảnh trám (tên file + mô tả ngắn từng cảnh).

### 5.3. Gửi sang Antigravity

- **Gửi TẤT CẢ** sang Antigravity: toàn bộ clip Flow + toàn bộ cảnh trám.
- **Không được giữ lại** clip nào. Antigravity cần đủ素材 để dựng.
- **Antigravity không tự tải clip qua URL** được (trình duyệt của nó không đăng nhập Google, lỗi 403) — source gửi Antigravity phải là **file thật** đã có trên Drive (clip Flow + cảnh trám), không gửi link/URL để Antigravity tự tải.

### 5.4. Lưu ý khi làm clip (tất cả các lưu ý của khách)

1. **Flow làm 100% clip theo kịch bản** — không dùng clip từ nguồn khác thay cho clip kịch bản.
2. **Cảnh trám là bổ sung, không thay thế clip kịch bản.** Cảnh trám dùng để lấp các đoạn cần thiết, làm video mượt hơn.
3. **Không có cổng tỉ lệ (ratio gate):** không FAIL / không BLOCK vì tỉ lệ clip kịch bản so với cảnh trám. **Chỉ ghi lại tỉ lệ thực tế T/R/A** (tỉ lệ clip theo kịch bản / cảnh trám / ...).
4. **Clip Flow không có thoại / lip-sync** — giọng đọc sẽ do Voice Studio tạo lại 100% ở Bước 4. Âm thanh gốc của Flow sẽ bị tắt hoàn toàn.
5. **Nhân vật trong clip Flow phải khớp với nhân vật cố định của kênh** (xem mục 6.7). Nếu Flow tạo ra nhân vật khác, phải làm lại clip đó.

---

## 6. BƯỚC 4 — ANTIGRAVITY DỰNG VIDEO

### 6.1. Quy tắc conversation — MỖI VIDEO MỘT CONVERSATION RIÊNG (QUAN TRỌNG NHẤT)

- **Mỗi video có một conversation Antigravity riêng. KHÔNG BAO GIỜ dùng chung một conversation cho nhiều video.**
- **Lý do:** Voice Studio chỉ chạy trong **một conversation / một máy ảo (VM)**. Conversation mới = VM mới, chưa có Voice Studio, chưa có voice database. Dùng chung conversation sẽ làm lẫn voice, lẫn source, lẫn kịch bản giữa các video.
- Model Antigravity là **"Neon High"** (tên đầy đủ có thể hiển thị là "Gemini 4 Neon High"). **Đừng nhầm với "Hydrogen High"** — đó là model Gemini viết kịch bản (mục 4.1), không phải model Antigravity.
- Trong **mỗi conversation mới**, làm theo đúng thứ tự:
  1. **Cài Voice Studio TRƯỚC** (mục 6.2).
  2. **Kiểm tra health OK** (mục 6.2).
  3. **RỒI MỚI dựng video** (mục 6.4).

### 6.2. Cài Voice Studio và kiểm tra health (làm TRƯỚC khi dựng, trong mỗi conversation mới)

**Bước 1 — Cài Voice Studio:**
- Cài Voice Studio trong conversation Antigravity mới (theo hướng dẫn cài đặt của Voice Studio).

**Bước 2 — Kiểm tra health OK bằng 2 cách (cả 2 đều phải OK):**
| Cách kiểm tra | Kết quả yêu cầu |
|---|---|
| GET `localhost:3900/health` | status `"ok"` |
| GET `/setup/status` | `models_ready: true` |

**Bước 3 — Chỉ khi cả 2 đều OK mới bắt đầu dựng video.**
- Nếu health **không OK**: không dựng video. Cài/khởi động lại Voice Studio **TRONG conversation đó** rồi kiểm tra lại cho đến khi OK; **không mở conversation mới** để "fix" khi health fail.
- **Không bao giờ** dựng video khi Voice Studio chưa sẵn sàng.

### 6.3. Voice clone — giọng đọc

- Voice Studio dùng **một voice clone nhất quán của kênh** cho mọi video (voice clone do khách cung cấp lúc setup — xem mục 9).
- Voice Studio **đọc lại 100% giọng** từ kịch bản đã gắn tag cảm xúc (`script-tagged.md`).
- Giọng đọc phải **tự nhiên / có cảm xúc**, có nhấn nhá, ngắt nghỉ và tốc độ phù hợp với hình ảnh. **Không bắt chước giọng của Flow.**
- **Tắt hoàn toàn âm thanh gốc** của Flow và của footage thật. Video cuối chỉ có **một track giọng duy nhất** (giọng Voice Studio).
- **Một giọng Việt duy nhất** cho mỗi video.
- Chuẩn hóa âm thanh: **−16 LUFS**, true peak **≤ −1 dBTP**.
- **Không chồng 2 giọng** lên nhau (không để giọng Flow + giọng Voice Studio cùng phát).
- Phụ đề theo **timestamp của giọng mới** (giọng Voice Studio), không theo timestamp của giọng Flow.

### 6.4. Antigravity prompt v2 — Dựng video (gửi đúng nguyên văn, MỘT LỆNH DUY NHẤT)

**Chuẩn bị trước khi gửi:**
- Đã gửi **tất cả source** vào conversation (clip Flow + cảnh trám).
- Đã gửi **kịch bản đã gắn tag** (`script-tagged.md`) vào conversation.

**Gửi prompt này đúng nguyên văn, cùng với source + kịch bản, trong MỘT lệnh duy nhất:**

> Đây là source và kịch bản tôi đã gửi cho bạn. Sử dụng Skill Editfortiktok để edit toàn bộ video từ kịch bản và source tôi cung cấp. Sử dụng Remotion để dựng video và Skill Voice Studio để tạo giọng đọc mới theo kịch bản, có nhấn nhá, ngắt nghỉ và tốc độ phù hợp với hình ảnh. Tắt hoàn toàn âm thanh gốc của Flow và footage thật. Tuân thủ tuyệt đối preset text căn giữa, Stroke đen, Shadow đen, LUT Action 5 cường độ 35% và thông số xuất video trong Skill. edit video phải thêm đầy đủ các hiệu ứng chuyển cảnh, sound effect, cảnh trám,..... Tự kiểm chứng toàn bộ video sau khi render. Nếu phát hiện lỗi thì sửa lại trước khi bàn giao file final.mp4.

**Lưu ý:**
- **Bản nguyên văn đầy đủ của prompt v2** (cùng prompt v3 + prompt #2) xem skill Prompt Gemini & Antigravity — file `prompts.md` (bản chuẩn dùng chung cho cả bộ plugin).
- **Không dùng skill Antigravity v4.1 đã cài sẵn** / file PROMPT.md của nó. (Skill Drive vẫn tuân theo.)
- **Gửi tất cả trong MỘT lệnh duy nhất** — không chia nhỏ thành nhiều lệnh, không gửi source trước rồi prompt sau.
- Antigravity phải dùng **Skill Editfortiktok + Remotion + Voice Studio** để dựng.

### 6.5. Text preset — BẮT BUỘC (thiếu Stroke hoặc Shadow = QC FAIL)

| Thành phần | Thông số |
|---|---|
| **Vị trí** | Text căn giữa. Highlight + Subtitle căn giữa, x = 540, chiều rộng tối đa 820px |
| **Highlight** | y = 390. Font Be Vietnam Pro ExtraBold, 76px → 58px. Màu #FFFFFF / #FFD633. **Stroke đen 5px. Shadow đen 0px 4px 6px rgba(0,0,0,0.8)** |
| **Subtitle** | y = 1490. Font Noto Serif Bold, 54px → 44px. **Stroke đen 4px. Shadow đen 0px 3px 4px rgba(0,0,0,0.8)** |

- **Cả Stroke VÀ Shadow đều bắt buộc — thiếu một trong hai là QC FAIL.**
- Text được render **SAU** LUT (LUT áp trước, text vẽ lên sau).

### 6.6. LUT và thông số xuất video

| Hạng mục | Thông số |
|---|---|
| **LUT** | Action 5, cường độ **35%** (file `Action5-35.cube`) |
| **Codec video** | H.264 |
| **Độ phân giải** | **1080x1920** (dọc) |
| **FPS** | **30fps** CFR |
| **Bitrate video** | **15 Mbps** VBR (script `verify-final.py` cho phép **12–18 Mbps**, tức 15 Mbps ±20% — xem mục 11.1) |
| **Codec âm thanh** | AAC-LC 44.1kHz stereo |
| **Bitrate âm thanh** | **192–200 kbps** (mục tiêu) |
| **Thời lượng** | **30–45 giây** |

- **Không dùng:** AI UHD, deblur, optical flow.
- Antigravity phải **thêm đầy đủ**: hiệu ứng chuyển cảnh, sound effect, cảnh trám.
- Antigravity **tự kiểm chứng toàn bộ video sau khi render**. Nếu phát hiện lỗi thì **sửa lại trước khi bàn giao** file `final.mp4`.

### 6.7. Nhân vật cố định (Character Lock)

- **Một nhân vật cố định cho MỌI video của kênh** (nhân vật do khách cung cấp lúc setup — xem mục 9). **Không đổi nhân vật theo video.**
- Nhân vật phải nhất quán trong mọi video: cùng một người, cùng phong cách, cùng đặc điểm nhận dạng.
- **Lưu ý:** ảnh nhân vật là khung hình cắt từ video của chính chủ kênh — chỉ dùng khi có quyền.

### 6.8. Cảnh trám trong Antigravity

- Antigravity dùng **cảnh trám** đã gửi (trong thư mục `canh-tram`) để lấp các đoạn cần thiết, làm video mượt hơn.
- **Không có cổng tỉ lệ:** chỉ ghi lại tỉ lệ thực tế T/R/A, không FAIL / BLOCK vì tỉ lệ.

### 6.9. Xử lý lỗi Antigravity

- Nếu Antigravity gặp lỗi: **tìm đúng lỗi** (đọc thông báo lỗi, xác định nguyên nhân) **hoặc mô tả đúng lỗi cho Antigravity và bảo Antigravity tự sửa lỗi đó**.
- **Không tự đoán** lỗi là gì. Không bỏ qua lỗi.
- Lỗi ở Bước 4 được tính vào **tổng số lần fix tối đa 2 lần** của video đó (xem mục 7.2).

---
## 7. BƯỚC 5 — FINAL-QC v4.1

### 7.1. 6 cổng kiểm tra

Final-QC kiểm tra **6 cổng**. Video phải **đạt cả 6 cổng** mới được đăng.

| Cổng | Kiểm tra cái gì | Cách kiểm tra |
|---|---|---|
| **1. Hình ảnh** | Chất lượng hình, đúng sản phẩm, đúng nhân vật, không lỗi hình | Xem toàn bộ video, đối chiếu với ảnh sản phẩm và nhân vật cố định |
| **2. Âm thanh** | Giọng Voice Studio rõ, không chồng giọng, không còn âm gốc Flow/footage, âm lượng chuẩn | Nghe toàn bộ video, kiểm tra chỉ có 1 track giọng |
| **3. Text** | Đúng text preset (mục 6.5) — **đủ Stroke + Shadow** | Kiểm tra từng dòng text trên màn hình |
| **4. Đồng bộ giọng-hình** | Mỗi câu thoại mô tả đúng những gì trên màn hình tại đúng giây đó | ASR có timestamp đối chiếu với khung hình từng giây |
| **5. Tỉ lệ** | Chỉ **ghi lại** tỉ lệ thực tế T/R/A | Ghi số liệu, **không FAIL** vì tỉ lệ |
| **6. Drive** | File final và các file kèm đã lưu đúng folder, mở lại được trên Drive | Mở lại Drive, kiểm tra file tồn tại và mở được |

### 7.2. Quy tắc fix — tối đa 2 lần

- **Tối đa 2 lần fix** cho mỗi video, tính **cả các lần fix ở giai đoạn Antigravity** (Bước 4).
- **Ví dụ:** nếu Antigravity đã fix 1 lần rồi, thì Final-QC chỉ còn 1 lần fix nữa.
- Sau **2 lần fix** mà vẫn không đạt: **báo lỗi**, không đăng file chưa kiểm chứng. Ghi rõ video khung giờ nào và lỗi gì.

### 7.3. Trạng thái QC

| Trạng thái | Ý nghĩa |
|---|---|
| `CHƯA CÓ FINAL` | Chưa có file `final.mp4` |
| `ĐANG QC` | Đang kiểm tra 6 cổng |
| `ĐANG FIX (1/2)` | Đang fix lần 1 trên tổng 2 lần |
| `BLOCKED` | Bị chặn, không fix được ngay (chờ thông tin / chờ khách) |
| `BÁO LỖI` | Đã fix 2 lần vẫn không đạt, báo lỗi cho khách |
| `ĐẠT — SẴN SÀNG ĐĂNG` | **Đã đạt cả 6 cổng, được đăng** |

- Chỉ video ở trạng thái **ĐẠT — SẴN SÀNG ĐĂNG** mới được đăng.

### 7.4. Lưu file QC và xác minh Drive

- Lưu **phiếu QC** (`phieu-qc.md`), **kịch bản** (`script.md` + `script-tagged.md`), **file PDP** (`product.md`), **SRT** (`final.srt`), **bảng đồng bộ** (`bang-dong-bo.md`) cạnh file `final.mp4` trong folder slot.
- **Mở lại Drive để xác minh** file final và các file kèm đã lưu đúng, mở được.
- **Lưu ý về bitrate âm thanh:** bitrate âm thanh **thấp hơn** mục tiêu 192–200 kbps là **GHI CHÚ, không phải FAIL**, khi giọng đọc rõ và ASR đầy đủ. Bitrate âm thanh **trên** 200 kbps là ghi chú khác — **kiểm tra lại render** (có thể render sai thông số).
- **Công cụ phiên âm (transcription):** dùng faster-whisper, model `faster-whisper-small` — script tham chiếu `~/workspace/goals/tiktok-shop-videos-with-shopping-cart/hidden_files/check-25-11/transcribe.py`, chạy trong venv `~/workspace/whisper-venv` (chỉ tham chiếu đường dẫn/câu lệnh, không copy script vào skill). Trích audio final ra `final-audio.wav` (ffmpeg, 16kHz mono) rồi chạy script để ra bản chép có timestamp; lưu thành SRT (`final.srt`). **Không dùng lệnh `whisper`**.

### 7.5. Script hỗ trợ QC (đi kèm skill này)

Skill này đi kèm 2 script trong thư mục `scripts/`:

| Script | Dùng để làm gì | Khi nào dùng |
|---|---|---|
| `verify-final.py` | Kiểm tra thông số kỹ thuật của `final.mp4` (độ phân giải, fps, CFR, codec, bitrate, màu yuv420p/BT.709, faststart, thời lượng, kích thước file) | Sau khi Antigravity bàn giao `final.mp4`, trước khi QC thủ công |
| `check-slot-folder.py` | Kiểm tra folder slot có đủ file yêu cầu không (script, clip, trám, final, QC) | Trước khi bắt đầu QC (`--stage pre`), hoặc sau QC (`--stage post`) |

**Script PASS KHÔNG có nghĩa là đạt QC:** `verify-final.py` chỉ kiểm tra thông số kỹ thuật (độ phân giải, fps, CFR, codec, bitrate, màu yuv420p/BT.709, faststart, thời lượng, kích thước file). Script **không kiểm tra** LUFS, text preset (Stroke + Shadow), LUT, nhân vật cố định, đồng bộ giọng-hình — các mục đó vẫn phải kiểm tra thủ công đủ 6 cổng Final-QC (mục 7.1). Script PASS chỉ có nghĩa là "đủ điều kiện chuyển sang QC thủ công", không phải "ĐẠT — SẴN SÀNG ĐĂNG".

**Cách dùng:** xem chi tiết trong mục 11.

---

## 8. QUY TẮC CHUNG ÁP DỤNG CHO MỌI BƯỚC SẢN XUẤT

### 8.1. An toàn tài khoản là trên hết

- **An toàn tài khoản trên cả hoa hồng / doanh thu / lượt xem / số lượng video.**
- Xác minh sản phẩm còn đang bán + còn đủ điều kiện affiliate **trước khi khóa** sản phẩm.
- Chỉ dùng nhạc có bản quyền thương mại (nhạc trong thư viện TikTok Studio).
- Nếu một câu hỏi về chính sách **không được giải quyết bằng quy tắc đã lưu**, kiểm tra **trang chính sách chính thức của TikTok / TikTok Shop (Việt Nam) trước**. Nếu không xác minh được tính tuân thủ thì **KHÔNG ĐĂNG**.
- Hành động trong phạm vi đã được cấp phép, không hỏi lại những gì đã được duyệt. Chỉ liên hệ khách khi thật sự cần.

### 8.2. Chống vi phạm (anti-violation) — áp dụng cho kịch bản, hình ảnh và video

- Sản phẩm trên màn hình phải là **đúng y hệt sản phẩm đã gắn link** (cùng loại, cùng màu, cùng mẫu).
- Chỉ nói tính năng **có trong trang sản phẩm của shop, đúng từng chữ**. Không bịa tính năng.
- **Không dùng từ tuyệt đối:** "cực kỳ", "số 1", "100%", "tốt nhất", "cam kết", ...
- **Không dùng sản phẩm trông như hàng giả.**
- **Cấm cụ thể — tai nghe A10 PRO:** tai nghe A10 PRO (Product ID `1731387361587463422`) đã bị phạt hàng giả — **không dùng lại** nếu chưa có phê duyệt của khách + bằng chứng rủi ro.
- **Không dùng vật nguy hiểm** (dao, lưỡi sắc, vật sắc nhọn, vũ khí, lửa), nhất là cận cảnh.
- **Không dùng mặt thật / giọng thật / trẻ em.**
- **Không dùng hàng nhái thương hiệu.**

### 8.3. Quy tắc giá che — MASKED (bắt buộc cho voice, text trên màn hình và caption)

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

### 8.4. Đồng bộ giọng-hình (A/V sync)

- **Mỗi câu thoại phải mô tả đúng những gì đang diễn ra trên màn hình tại đúng giây đó.**
- Kiểm tra bằng **ASR có timestamp** đối chiếu với khung hình trước khi bàn giao final.
- Nếu câu thoại nói về A mà hình ảnh đang hiện B → **lỗi đồng bộ, phải fix**.

### 8.5. Một video lỗi không dừng các video khác

- Một video bị lỗi (không đạt QC, Antigravity lỗi, Flow lỗi) **không làm dừng** các video khác.
- Tiếp tục sản xuất các video còn lại theo đúng thứ tự slot.
- Video lỗi được fix riêng (tối đa 2 lần) hoặc báo lỗi, không ảnh hưởng tiến độ chung.

### 8.6. Lưu trạng thái theo từng giai đoạn

- **Lưu trạng thái sau mỗi bước** (đã chọn sản phẩm / đã có kịch bản / đã có clip Flow / đã có final / đã QC).
- Nếu bị gián đoạn (mất kết nối, hết phiên, lỗi hệ thống), **tiếp tục từ giai đoạn đã lưu**, không làm lại từ đầu.

### 8.7. Xử lý CAPTCHA

- **Trình duyệt thường tự vượt qua được CAPTCHA** (với đủ nỗ lực) — để trình duyệt tự xử lý trước; khi trình duyệt đang xử lý CAPTCHA thì bảo trình duyệt tiếp tục tự xử lý.
- Chỉ nhờ khách giải CAPTCHA khi **đã thử mọi cách mà trình duyệt vẫn không qua được**: báo khách, đề nghị khách **tự giải CAPTCHA bằng trình duyệt live** (khách cầm trình duyệt, giải CAPTCHA, rồi trả lại cho agent tiếp tục từ chỗ dừng).
- **Không đề nghị khách giải CAPTCHA cho:** công việc chạy theo lịch, công việc tự động chạy nền, công việc do web artifact khởi động — các công việc này không có khách ở đó để giải.
- Khi trang web từ chối agent AI: báo khách là trang đó không cho phép, dùng phương án thay thế (nếu có), hoặc đề nghị khách tự làm bằng trình duyệt live.

---

## 9. THÔNG TIN CẦN LẤY TỪ KHÁCH LÚC SETUP (KHÔNG CÓ SẴN TRONG SKILL NÀY)

Bộ skill này **không chứa bất kỳ thông tin tài khoản nào**. Trước khi chạy quy trình sản xuất, agent phải lấy các thông tin sau từ khách (lúc setup môi trường làm việc). **Không dùng thông tin tài khoản của bất kỳ ai khác.**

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

---

## 10. CHECKLIST TỔNG — MỖI VIDEO (LÀM XONG 5 BƯỚC)

### Trước khi sản xuất
- [ ] Sản phẩm đã qua bộ lọc cứng, đã xác minh còn bán + đủ điều kiện affiliate.
- [ ] Đã thu thập đủ thông tin sản phẩm + hình ảnh.
- [ ] Folder slot đã tạo trên Drive.

### Bước 2 — Kịch bản
- [ ] Đã gửi hình ảnh + thông tin sản phẩm vào Gemini.
- [ ] Đã gửi prompt v3 đúng nguyên văn (kèm price guardrail — guardrail là đoạn 2 của prompt v3, gửi cùng một lần).
- [ ] Đã gửi prompt #2 đúng nguyên văn (thêm lệnh cảm xúc).
- [ ] Kịch bản không có giá chính xác; nếu nhắc giá chỉ ở dạng che (mục 8.3).
- [ ] Đã lưu `script.md` (trơn) và `script-tagged.md` (gắn tag) ở folder slot.

### Bước 3 — Flow
- [ ] Đã ném ảnh thật của sản phẩm vào Flow làm ảnh tham chiếu (ít nhất 1 ảnh; nhiều góc nếu có — PDP/listing, ảnh chi tiết; không có ảnh dùng được thì không làm video, báo CHỜ ẢNH).
- [ ] Flow đã tạo đủ clip theo số cảnh trong kịch bản (`flow-canh-C*.mp4`).
- [ ] Clip Flow không có thoại / lip-sync.
- [ ] Đã tìm đủ cảnh trám (`tram-*.mp4` + `manifest-tram.md` trong `canh-tram/`).
- [ ] Đã ghi lại tỉ lệ thực tế T/R/A.

### Bước 4 — Antigravity
- [ ] Video dựng trong conversation Antigravity **riêng** của video đó.
- [ ] Voice Studio đã cài và health OK **trước khi dựng** (health "ok" + models_ready true).
- [ ] Đã gửi **tất cả** source + kịch bản gắn tag + prompt v2 trong **MỘT lệnh duy nhất**.
- [ ] Giọng đọc là voice clone của kênh, một giọng duy nhất, không còn âm gốc Flow/footage.
- [ ] Text đủ Stroke + Shadow, LUT Action 5 35%.
- [ ] Đúng thông số xuất (1080x1920, 30fps, 15 Mbps, AAC 192–200 kbps, 30–45s).
- [ ] Nhân vật trong video khớp với nhân vật cố định của kênh.

### Bước 5 — Final-QC
- [ ] Đã kiểm tra cả 6 cổng.
- [ ] Trạng thái **ĐẠT — SẴN SÀNG ĐĂNG**.
- [ ] `final.mp4` + phiếu QC (`phieu-qc.md`) + kịch bản + PDP (`product.md`) + SRT (`final.srt`) + bảng đồng bộ (`bang-dong-bo.md`) đã lưu trong folder slot.
- [ ] Đã **mở lại Drive xác minh** file final và các file kèm.

---

## 11. SCRIPTS ĐI KÈM

### 11.1. `scripts/verify-final.py` — Kiểm tra thông số kỹ thuật của `final.mp4`

**Mục đích:** kiểm tra file `final.mp4` có đúng thông số xuất video (mục 6.6) không, trước khi QC thủ công.

**Cách dùng:**
```bash
python3 scripts/verify-final.py /đường/dẫn/đến/final.mp4
python3 scripts/verify-final.py /đường/dẫn/đến/final.mp4 --decode   # thêm kiểm tra decode bằng ffmpeg -xerror
```

**Kiểm tra:**
- Độ phân giải = 1080x1920.
- FPS = 30, CFR (avg fps khớp r_frame_rate).
- Codec video = H.264.
- Màu: yuv420p, BT.709.
- faststart (moov trước mdat).
- Bitrate video ≈ 15 Mbps (cho phép **12–18 Mbps, tức 15 Mbps ±20%** — dung sai này ghi rõ ở mục 6.6; script chỉ dùng bitrate của **track video**, không dùng bitrate tổng của file; ngoài 12–18 Mbps là FAIL).
- Codec âm thanh = AAC, 44.1kHz, stereo.
- Bitrate âm thanh = 192–200 kbps. **Phân biệt thấp/cao:** thấp hơn 192 kbps là **GHI CHÚ, không phải FAIL**, khi giọng rõ và ASR đầy đủ; **trên 200 kbps** là ghi chú khác — **kiểm tra lại render** (có thể render sai thông số). So sánh theo kbps làm tròn (±0.5 kbps) để tránh ghi chú giả do encoder — ví dụ 191975 bps vẫn tính là 192 kbps.
- Thời lượng = 30–45 giây.
- Kích thước file: không 0; trên 128 MB là GHI CHÚ (cần bản đăng riêng nếu vượt giới hạn tải thực tế; giữ master).

**Kết quả:** in ra `PASS` / `NOTE` / `FAIL` cho từng hạng mục, và kết luận chung.

**Script PASS KHÔNG có nghĩa là đạt QC:** script chỉ kiểm tra thông số kỹ thuật. Script **không kiểm tra** LUFS, text preset (Stroke + Shadow), LUT, nhân vật cố định, đồng bộ giọng-hình — các mục đó vẫn phải kiểm tra thủ công đủ 6 cổng Final-QC (mục 7.1). Script PASS chỉ có nghĩa là "đủ điều kiện chuyển sang QC thủ công".

**Bản script đã chốt:** đây là bản `verify-final.py` duy nhất dùng chung cho toàn bộ bộ plugin (đồng bộ với skill Làm Antigravity) — kiểm tra: faststart, CFR, yuv420p, BT.709, file ≤ 128 MB, cờ `--decode`, bitrate video 12–18 Mbps dạng FAIL; thông điệp có dấu tiếng Việt.

**Yêu cầu:** máy đã cài `ffprobe` và `ffmpeg` (thuộc bộ FFmpeg).

### 11.2. `scripts/check-slot-folder.py` — Kiểm tra folder slot có đủ file không

**Mục đích:** kiểm tra một folder slot có đủ các file yêu cầu không (kịch bản, clip Flow, cảnh trám, final, phiếu QC).

**Cách dùng:**
```bash
python3 scripts/check-slot-folder.py /đường/dẫn/đến/folder-slot [--stage pre|post]
```

- `--stage pre` (mặc định): kiểm tra **trước QC** — yêu cầu `script.md`, `script-tagged.md`, clip Flow, `canh-tram/` + `manifest-tram.md`, `final.mp4`, `product.md` (PDP). `phieu-qc.md`, `final.srt`, `bang-dong-bo.md` chưa có ở giai đoạn này là **bình thường** (chỉ ghi NOTE, không FAIL) vì phiếu QC/SRT/bảng đồng bộ là **kết quả của QC**.
- `--stage post`: kiểm tra **sau QC** — yêu cầu thêm `phieu-qc.md`, `final.srt`, `bang-dong-bo.md` (đủ bộ hồ sơ QC theo mục 2.4/7.4).

**Kiểm tra:**
- Có `script.md` và `script-tagged.md` không.
- Có ít nhất 1 clip `flow-canh-C*.mp4` không.
- Có thư mục `canh-tram/` với ít nhất 1 file `tram-*.mp4` và `manifest-tram.md` không.
- Có `final.mp4` không.
- Có `product.md` (file PDP) không.
- (Chỉ ở `--stage post`) Có `phieu-qc.md`, `final.srt`, `bang-dong-bo.md` không.

**Kết quả:** liệt kê file còn thiếu (nếu có) và kết luận folder đã đủ hay chưa.

---

*Bộ skill này theo workflow mới nhất (cập nhật 07/12/2026). Workflow cũ không đưa vào. Bộ skill không chứa bất kỳ thông tin tài khoản nào. Khi có quy tắc mới, cập nhật cả bộ skill này và workflow.*

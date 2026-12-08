# BỘ MẪU PROMPT CHUẨN — GEMINI & ANTIGRAVITY

> **Tài liệu hướng dẫn mẫu prompt dùng chung** cho bộ plugin sản xuất video TikTok Shop Affiliate (`tiktok-viet-kich-ban`, `tiktok-lam-video-flow`, `tiktok-lam-antigravity`, `tiktok-lam-drive`).
> **Lưu ý cấu hình kênh:** Các mẫu dưới đây dùng chung cho mọi kênh. Thông tin nhân vật cố định, profile giọng Voice Studio và thư mục Drive được lấy theo cấu hình riêng của từng kênh ở bước thiết lập:
> - Nhân vật cố định của kênh: `[lấy từ cấu hình kênh ở bước setup]`
> - Profile giọng Voice Studio của kênh: `[lấy từ cấu hình kênh ở bước setup]`

---

## PHẦN 1: GEMINI — VIẾT KỊCH BẢN (thực hiện cho từng video)

### Bước 1: Chuẩn bị phiên chat
Mở phiên chat Gemini mới, đính kèm ảnh sản phẩm và thông tin đã xác minh trên trang sản phẩm (tên, mức giá tham khảo, đánh giá, thông tin shop, tính năng thực tế). Chọn model **Hydrogen High** (*Gemini 4 Hydrogen High*); nếu giao diện đổi tên model thì xác nhận lại với người dùng.

### Bước 2: Mẫu prompt viết kịch bản v3

```text
Mình đã gửi kèm hình ảnh và thông tin thực tế của sản phẩm. Dựa trên thông tin đó, hãy dùng phong cách @humanizer để viết giúp mình một kịch bản lời thoại dài khoảng 40 giây theo cấu trúc AIDA.

Yêu cầu phong cách:
- Ngôn ngữ tự nhiên, chân thực như người dùng thật đang chia sẻ trải nghiệm hằng ngày (tạo cảm giác gần gũi, không phô trương hay ép mua).
- Chạm đúng vấn đề thực tế mà người xem thường gặp và giải quyết bằng đúng tính năng đã ghi trên thông tin sản phẩm.
- Mở đầu (3 giây đầu) thật cuốn hút bằng tình huống bất ngờ, câu hỏi gợi tò mò hoặc cao trào cảm xúc tự nhiên, vẫn văn minh và tuân thủ chính sách TikTok Shop.
- Chỉ xuất phần lời đọc (voice script), không thêm mô tả cảnh quay, không thêm chữ trang trí hay lời dẫn mở đầu/kết thúc thừa.

Quy ước khi nhắc đến giá (vì giá khuyến mãi TikTok Shop thay đổi theo từng khung giờ):
- Nếu giá trong khoảng 70.000–99.000₫: chỉ diễn đạt theo khoảng như "vài chục nghìn" hoặc "mấy chục nghìn", không nêu con số cụ thể.
- Nếu ở mức giá khác: dùng chữ số đầu kèm "x" / "xx" (ví dụ: 178.000₫ -> "tầm 1xx cá", 56.000₫ -> "tầm 5x cá", 234.000₫ -> "tầm 2xx cá").
- Không ghi giá cố định từng đồng, không dùng cách nói "chỉ còn hơn + số" hay "chưa đến XXX cá" với con số cụ thể.
```

### Bước 3: Lưu bản kịch bản thuần
Sau khi Gemini hoàn tất và đã kiểm tra đúng thông tin sản phẩm, lưu thành file **`script.md`** (bản thuần dùng cho **Google Flow**).

### Bước 4: Mẫu prompt gắn thẻ cảm xúc #2 (dùng trong cùng phiên chat Gemini)

```text
Bên dưới là bảng thẻ cảm xúc hợp lệ của Voice Studio. Bạn hãy giữ nguyên nội dung lời thoại vừa viết và gắn thêm các thẻ cảm xúc phù hợp (mật độ khoảng 3–8 thẻ / 110 từ) để giọng đọc sinh động, có điểm nhấn, ngắt nghỉ tự nhiên và mở đầu thật cuốn hút. Chỉ sử dụng các thẻ có trong bảng bên dưới.
```

### Bước 5: Lưu bản đã gắn thẻ cảm xúc
Kiểm tra lại lời thoại khớp với `script.md` và mật độ thẻ hợp lý, sau đó lưu thành file **`script-tagged.md`** (dùng cho **Antigravity / Voice Studio**). Không trộn lẫn hai bản.

### Bảng thẻ cảm xúc Voice Studio hợp lệ (gửi kèm Bước 4)

| Thẻ | Tác dụng | Cách dùng |
|---|---|---|
| `[pause]` | Ngắt nghỉ ngắn | Giữa 2 câu hoặc 2 ý |
| `[pause 500ms]` | Ngắt nghỉ 500ms | Tạo nhịp nhấn ngắn |
| `[pause 1.5s]` | Ngắt nghỉ 1,5 giây | Tạo khoảng lặng trước chi tiết chính |
| `[emphasis]...[/emphasis]` | Nhấn giọng cả cụm từ | Bọc nguyên cụm, không bọc 1 từ rời |
| `[slow]...[/slow]` | Đọc chậm lại | Đoạn mô tả vấn đề cần lắng đọng |
| `[fast]...[/fast]` | Đọc nhanh, hào hứng | Đoạn liệt kê tiện ích sản phẩm |
| `[laughter]` | Tiếng cười tự nhiên | Sau câu đùa nhẹ |
| `[sigh]` | Tiếng thở dài nhẹ | Khi kể tình huống bất tiện thường gặp |
| Dấu `...` | Ngắt nhịp gợi tò mò | Cuối câu mở |
| Dấu `!` | Tăng năng lượng | Câu cảm thán tự nhiên |
| Xuống dòng | Lấy hơi | Ngắt đoạn rõ ràng |

**Lưu ý thẻ không hỗ trợ:** Không sử dụng thẻ kiểu ElevenLabs (`[excited]`, `[whispers]`, `[happy]`, ...) hoặc thẻ XML SSML (`<emphasis>`, `<break>`, ...) vì Voice Studio có thể đọc thành lời.

### Lưu ý chung khi viết kịch bản
- Giữ sự tự nhiên của câu chữ, không ép cứng số từ.
- Nội dung mở đầu luôn tuân thủ Chính sách Cộng đồng & Thương mại TikTok Shop: sản phẩm chính hãng, an toàn cho đời sống gia dụng, thông tin trung thực theo PDP và phù hợp khán giả phổ thông.
- Mỗi video dùng một phiên chat Gemini riêng.

---

## PHẦN 2: ANTIGRAVITY — DỰNG VIDEO (thực hiện sau khi có source & kịch bản)

### Bước 1: Mở conversation mới
Mở một **conversation Antigravity mới** cho từng video để tránh tràn ngữ cảnh và nhầm lẫn giữa các video.

### Bước 2: Khởi động Voice Studio và kiểm tra trạng thái sẵn sàng
- Cài đặt/khởi động **Voice Studio** trước tiên trong conversation mới.
- Xác nhận dịch vụ Voice Studio đã sẵn sàng hoạt động (`health` đạt trạng thái `ok` và `models_ready` là `true`) rồi mới tiến hành dựng video.
- Nếu dịch vụ chưa sẵn sàng, khởi động lại ngay trong conversation đó và kiểm tra lại.
- Sử dụng đúng profile giọng đọc Voice Studio đã thiết lập cho kênh hiện tại (`[lấy từ cấu hình kênh ở bước setup]`).

### Bước 3: Chuẩn bị file source trên Drive
Tải đầy đủ các file source thật (clip Flow + clip trám) vào thư mục slot tương ứng trên Google Drive của kênh.

### Bước 4: Mẫu prompt dựng video Antigravity v2

Đính kèm source, file **`script-tagged.md`** và nội dung yêu cầu dựng dưới đây:

```text
Mình đã gửi kèm source video và kịch bản đã gắn thẻ cảm xúc (script-tagged.md). Hãy sử dụng Skill Editfortiktok cùng Remotion và Voice Studio để dựng hoàn chỉnh video theo đúng quy chuẩn của skill:

1. Âm thanh: Tạo giọng đọc mới bằng Voice Studio từ kịch bản có thẻ cảm xúc với nhịp nhấn nhá, ngắt nghỉ khớp hình ảnh; tắt hoàn toàn âm thanh gốc của clip Flow và footage phụ; chuẩn hóa giọng đọc quanh −16 LUFS (true peak <= −1 dBTP).
2. Hình ảnh & chữ: Áp dụng đúng preset chữ căn giữa (Stroke đen và Shadow đen), LUT Action 5 cường độ 35%, bổ sung chuyển cảnh mượt, hiệu ứng âm thanh nhẹ và cảnh trám phù hợp.
3. Xuất file & kiểm tra: Xuất file final.mp4 theo đúng thông số trong Skill Editfortiktok (H.264 1080x1920, 30fps, mục tiêu ~15 Mbps, AAC 44.1kHz). Tự kiểm tra lại toàn bộ hình ảnh, chữ, đồng bộ giọng-hình và âm thanh sau khi render; nếu phát hiện lỗi kỹ thuật thì chỉnh sửa trước khi bàn giao final.mp4.
```

### Bước 5: Kiểm tra & Final-QC
Sau khi nhận `final.mp4`, tiến hành kiểm duyệt theo quy trình Final-QC 6 cổng; nếu cần chỉnh sửa thì mô tả rõ lỗi để Antigravity cập nhật lại (tối đa 2 lượt chỉnh sửa).

### Lưu ý khi dựng trên Antigravity
- Sử dụng **Skill Editfortiktok** cùng mẫu dựng v2 ở Bước 4.
- Model khuyến nghị trên Antigravity: **Neon High** (*Gemini 4 Neon High*).
- Đảm bảo gửi đúng bản **`script-tagged.md`** cho Antigravity (bản `script.md` chỉ dùng cho Flow).

---

## TÓM TẮT LUỒNG LÀM VIỆC (1 VIDEO)

```text
1. Gemini (Mẫu viết kịch bản v3)      -> script.md (bản thoại thuần)
2. Gemini (Mẫu gắn thẻ cảm xúc #2)    -> script-tagged.md (bản có thẻ cảm xúc)
3. Google Flow dùng script.md         -> bộ clip gốc (flow-canh-C1.mp4 ...)
4. Chuẩn bị cảnh trám & tải toàn bộ source lên thư mục slot trên Drive
5. Antigravity (conversation mới -> Voice Studio sẵn sàng -> Mẫu dựng v2 + script-tagged.md)
                                      -> final.mp4
6. Final-QC 6 cổng -> chỉnh sửa nếu cần (tối đa 2 lượt) -> đăng bài
```

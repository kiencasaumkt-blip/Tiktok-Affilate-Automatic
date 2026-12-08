---
name: tiktok-prompt-gemini-antigravity
description: Tài liệu mẫu prompt chuẩn cho quy trình sản xuất video TikTok Shop Affiliate hợp lệ bằng Gemini và Antigravity — gồm mẫu viết kịch bản AIDA ~40 giây tự nhiên, mẫu gắn thẻ cảm xúc Voice Studio và mẫu hướng dẫn dựng video bằng Remotion + Editfortiktok. Toàn bộ tài liệu không chứa thông tin tài khoản thật và tuân thủ chính sách thương mại điện tử TikTok Shop.
---

# MẪU PROMPT CHUẨN GEMINI + ANTIGRAVITY — TikTok Shop Affiliate

> **Phạm vi sử dụng:** Tài liệu này cung cấp các mẫu câu hướng dẫn (prompt template) tiêu chuẩn cho hai công đoạn sáng tạo nội dung video bán hàng hợp lệ: (1) viết kịch bản sản phẩm trên Gemini và (2) dựng video trên Antigravity.
> **File mẫu đầy đủ:** `prompts.md` (đi cùng skill này).
> **An toàn & quyền riêng tư:** Skill không chứa thông tin tài khoản, thông tin đăng nhập, voice clone ID hay đường dẫn riêng tư. Các cấu hình riêng của từng kênh chỉ được nhập ở bước thiết lập và luôn tôn trọng xác nhận của người dùng khi nền tảng yêu cầu.
> **Đồng bộ:** Thống nhất với `tiktok-viet-kich-ban`. Khi cập nhật quy chuẩn mới, cập nhật đồng bộ cả hai tài liệu.

---

## 0. Mục đích và vị trí trong quy trình

### 0.1. Tổng quan 3 mẫu prompt

| Mẫu prompt | Công cụ sử dụng | Ngữ cảnh áp dụng | Đầu ra |
|---|---|---|---|
| **Mẫu viết kịch bản v3** | Gemini | Phiên chat Gemini mới (1 phiên / 1 video) | `script.md` (bản thoại thuần cho Google Flow) |
| **Mẫu gắn thẻ cảm xúc #2** | Gemini | Cùng phiên chat Gemini ngay sau khi duyệt kịch bản thuần | `script-tagged.md` (bản có thẻ nhịp/cảm xúc cho Voice Studio) |
| **Mẫu dựng video Antigravity v2** | Antigravity | Conversation mới (1 conversation / 1 video) sau khi Voice Studio sẵn sàng | `final.mp4` → chuyển sang Final-QC → đăng bài |

### 0.2. Luồng sản xuất 1 video

```text
1. Gemini (Mẫu viết kịch bản v3)      -> script.md (bản thoại thuần)
2. Gemini (Mẫu gắn thẻ cảm xúc #2)    -> script-tagged.md (bản có thẻ cảm xúc)
3. Google Flow dùng script.md         -> bộ clip gốc (flow-canh-C1.mp4 ...)
4. Chuẩn bị cảnh trám & tải toàn bộ source lên thư mục slot trên Drive
5. Antigravity (conversation mới -> khởi động Voice Studio sẵn sàng -> dựng bằng Mẫu v2 + script-tagged.md)
                                      -> final.mp4
6. Final-QC 6 cổng -> chỉnh sửa nếu cần (tối đa 2 lượt) -> đăng bài
```

### 0.3. Phân tách 2 bản kịch bản

| File | Nội dung | Công cụ sử dụng | Lưu ý |
|---|---|---|---|
| **`script.md`** | Lời thoại thuần, không chứa thẻ cảm xúc | **Google Flow** | Không dùng cho Antigravity |
| **`script-tagged.md`** | Lời thoại đã gắn thẻ nhịp/cảm xúc Voice Studio | **Antigravity / Voice Studio** | Không dùng cho Google Flow |

---

## 1. Mẫu viết kịch bản v3 (Gemini)

### 1.1. Chuẩn bị trước khi viết
1. Mở một **phiên chat Gemini mới** cho từng video để tránh lẫn thông tin giữa các sản phẩm.
2. Chọn model **Hydrogen High** (có thể hiển thị là *Gemini 4 Hydrogen High*). Nếu tên model thay đổi trên giao diện, kiểm tra lại và xác nhận với người dùng trước khi chọn model khác.
3. Đính kèm **ảnh sản phẩm + thông tin sản phẩm đã xác minh từ trang sản phẩm (PDP)**: tên sản phẩm, khoảng giá tham khảo, đánh giá, thông tin shop, tính năng thực tế đã ghi trên PDP.
4. Giữ yêu cầu gọn theo đúng cấu trúc mẫu trong `prompts.md` (Phần 1, Bước 2).

### 1.2. Ý nghĩa từng thành phần trong mẫu viết kịch bản
| Thành phần | Mục tiêu sáng tạo |
|---|---|
| Phong cách `@humanizer` | Viết tự nhiên như người dùng thật đang chia sẻ trải nghiệm sử dụng hằng ngày. Nếu môi trường Gemini chưa cài `@humanizer`, giữ nguyên yêu cầu viết tự nhiên — phần mô tả đã đủ rõ. |
| Thời lượng ~40 giây | Phù hợp nhịp xem video ngắn (30–45 giây). |
| Cấu trúc AIDA | Attention (mở đầu thu hút) → Interest (điểm nổi bật) → Desire (lợi ích thực tế) → Action (gợi ý xem giỏ hàng). |
| Giọng điệu chân thực | Chia sẻ gần gũi, dễ nghe, không phô trương hay gây cảm giác ép mua. |
| Chạm đúng vấn đề thực tế | Nêu tình huống đời sống quen thuộc mà sản phẩm giúp giải quyết dựa trên công dụng thật trên PDP. |
| Mở đầu cuốn hút (Hook 3 giây) | Tạo sự chú ý bằng tình huống bất ngờ, câu hỏi tò mò hoặc cao trào cảm xúc tự nhiên, vẫn văn minh và đúng chính sách TikTok. |
| Chỉ xuất lời thoại | Xuất nguyên phần lời đọc (voice script), không kèm ghi chú cảnh quay hay chữ trang trí để dễ đưa trực tiếp sang bước sau. |

### 1.3. Kiểm tra sau khi Gemini tạo xong
- Xác minh mọi tính năng nêu trong kịch bản đều có trên trang sản phẩm (PDP).
- Đảm bảo không dùng từ ngữ khẳng định tuyệt đối (`số 1`, `100%`, `tốt nhất`, `cam kết`).
- Kiểm tra phần nhắc giá (nếu có) theo quy chuẩn khoảng giá ước lượng ở Mục 2.
- Nếu cần tinh chỉnh, yêu cầu Gemini chỉnh trong cùng phiên chat (tối đa 2 lượt), sau đó lưu thành `script.md`.

---

## 2. Quy chuẩn diễn đạt khoảng giá ước lượng (v4)

Vì giá khuyến mãi trên TikTok Shop thay đổi liên tục theo từng khung giờ live/voucher, kịch bản và chữ trên video **không ghi con số giá cố định** để tránh sai lệch giá khi người xem bấm vào giỏ hàng:

| Mức giá tham khảo | Cách diễn đạt gợi ý | Ví dụ |
|---|---|---|
| 70.000–99.000₫ | Nói theo khoảng: *"vài chục nghìn"* hoặc *"mấy chục nghìn"* | Giá 89.000₫ → *"chỉ vài chục nghìn"* |
| Các mức giá khác | Nêu chữ số đầu kèm `x` / `xx` để ước lượng khoảng giá | 178.000₫ → *"tầm 1xx cá"*; 56.000₫ → *"tầm 5x cá"*; 234.000₫ → *"tầm 2xx cá"* |

**Lưu ý khi kiểm tra:**
- Không viết giá chính xác từng đồng; không dùng cụm *"chỉ còn hơn + số"* hay *"chưa đến XXX cá"* với con số cụ thể.
- Nếu giá thực tế trong Showcase thay đổi vượt khỏi khoảng ước lượng, bỏ hẳn câu nhắc giá khỏi kịch bản và caption để đảm bảo thông tin trung thực với người mua.

---

## 3. Mẫu gắn thẻ cảm xúc Voice Studio (#2 — Gemini)

### 3.1. Thời điểm áp dụng
- Thực hiện **ngay sau khi chốt `script.md`**, trong **cùng phiên chat Gemini**.
- Đính kèm bảng thẻ cảm xúc hợp lệ bên dưới cùng mẫu prompt #2 trong `prompts.md` (Phần 1, Bước 4).

### 3.2. Bảng thẻ cảm xúc Voice Studio hợp lệ

| Thẻ | Tác dụng | Cách dùng |
|---|---|---|
| `[pause]` | Ngắt nghỉ ngắn | Giữa 2 câu hoặc 2 ý |
| `[pause 500ms]` | Ngắt nghỉ 500ms | Tạo nhịp nhấn ngắn |
| `[pause 1.5s]` | Ngắt nghỉ 1,5 giây | Tạo khoảng lặng trước thông tin chính |
| `[emphasis]...[/emphasis]` | Nhấn giọng cả cụm từ | Bọc nguyên cụm (VD: `[emphasis]tiết kiệm thời gian hẳn luôn[/emphasis]`) |
| `[slow]...[/slow]` | Đọc chậm lại | Khi mô tả vấn đề cần nhấn nhá |
| `[fast]...[/fast]` | Đọc nhanh, hào hứng | Khi liệt kê nhanh các tiện ích |
| `[laughter]` | Tiếng cười tự nhiên | Sau câu đùa nhẹ |
| `[sigh]` | Tiếng thở dài nhẹ | Khi kể tình huống bất tiện thường gặp |
| Dấu `...` | Ngắt nhịp gợi tò mò | Cuối câu mở |
| Dấu `!` | Tăng năng lượng giọng | Câu cảm thán tự nhiên |
| Xuống dòng | Lấy hơi | Ngắt đoạn rõ ràng |

- **Mật độ thẻ chuẩn:** 3–8 thẻ / 110 từ để giọng đọc tự nhiên, có điểm nhấn.
- **Không dùng thẻ ngoài danh sách trên** (như thẻ kiểu ElevenLabs `[excited]`, `[whispers]` hay thẻ XML SSML `<break>`, `<emphasis>`) vì Voice Studio có thể đọc thành chữ.
- Sau khi kiểm tra lời thoại giữ nguyên nội dung của `script.md`, lưu thành `script-tagged.md`.

---

## 4. Mẫu dựng video Antigravity v2

### 4.1. Chuẩn bị trước khi dựng
1. Mở một **conversation Antigravity mới** cho từng video để giữ ngữ cảnh sạch và chính xác.
2. Khởi động **Voice Studio** trước tiên trong conversation đó và xác nhận dịch vụ đã ở trạng thái sẵn sàng (`health = ok` và `models_ready = true`). Nếu chưa sẵn sàng, khởi động lại trong cùng conversation rồi kiểm tra lại trước khi dựng.
3. Tải toàn bộ file source thật (clip Flow + clip trám) vào thư mục slot trên Google Drive để Antigravity truy cập trực tiếp.
4. Dùng đúng profile giọng Voice Studio đã thiết lập sẵn cho kênh hiện tại (lấy từ bước setup).

### 4.2. Gửi yêu cầu dựng video
Đính kèm source, `script-tagged.md` và nội dung mẫu Antigravity v2 trong `prompts.md` (Phần 2, Bước 4). Yêu cầu gồm các tiêu chuẩn chính:
- Sử dụng **Skill Editfortiktok** + **Remotion** + **Voice Studio** để tạo giọng đọc mới khớp nhịp hình ảnh.
- Tắt âm thanh gốc của clip Flow và footage phụ; giữ âm lượng giọng đọc chuẩn **−16 LUFS**, true peak ≤ **−1 dBTP**.
- Áp dụng đúng preset chữ căn giữa (Stroke đen + Shadow đen), **LUT Action 5 cường độ 35%**, chuyển cảnh, sound effect nhẹ và cảnh trám hợp lý.
- Xuất file `final.mp4` chuẩn **H.264 1080×1920, 30fps, ~15 Mbps, AAC 44.1kHz**, tự kiểm tra kỹ lỗi kỹ thuật trước khi bàn giao.

### 4.3. Lưu ý về model
- Model Antigravity tiêu chuẩn: **Neon High** (*Gemini 4 Neon High*), phân biệt với **Hydrogen High** (dùng ở Gemini viết kịch bản). Nếu giao diện đổi tên model, xác nhận lại với người dùng.

---

## 5. Tuân thủ chính sách TikTok Shop & chất lượng nội dung

Mọi kịch bản và video đều ưu tiên tính trung thực, an toàn và chuẩn mực thương mại điện tử:
- **Đúng sản phẩm thực tế:** Hình ảnh trên video trùng khớp hoàn toàn với sản phẩm gắn trong giỏ hàng; chỉ giới thiệu tính năng đã xác minh trên PDP.
- **Ngôn từ chuẩn mực:** Không dùng từ ngữ khẳng định tuyệt đối hoặc gây hiểu nhầm về công dụng.
- **Nội dung lành mạnh:** Chỉ lựa chọn sản phẩm chính hãng, an toàn cho sinh hoạt đời sống, phù hợp với khán giả phổ thông và Chính sách Cộng đồng TikTok Shop.
- **Đồng bộ giọng – hình:** Mỗi câu thoại mô tả đúng chi tiết đang hiển thị tại thời điểm đó; một video dùng duy nhất một giọng đọc tiếng Việt rõ ràng.
- Khi có bất kỳ xung đột nào giữa ý tưởng hook và chính sách nền tảng, **chính sách an toàn của nền tảng luôn được ưu tiên hàng đầu**.

---

## 6. Xử lý sự cố thường gặp

| Tình huống | Cách xử lý |
|---|---|
| Kịch bản có con số giá cố định | Nhờ Gemini chỉnh lại theo quy chuẩn khoảng giá ước lượng ở Mục 2 (tối đa 2 lượt) rồi lưu. |
| Bản `script-tagged.md` xuất hiện thẻ lạ | Gỡ thẻ ngoài bảng Mục 3.2 và gắn lại bằng đúng thẻ hợp lệ. |
| Mật độ thẻ ngoài khoảng 3–8 thẻ / 110 từ | Điều chỉnh lại mật độ trong cùng phiên chat Gemini. |
| Gửi nhầm bản kịch bản giữa Flow và Antigravity | Dừng bước hiện tại và gửi lại đúng file (`script.md` cho Flow, `script-tagged.md` cho Antigravity). |
| Voice Studio chưa sẵn sàng | Khởi động lại dịch vụ Voice Studio trong cùng conversation và xác nhận sẵn sàng trước khi dựng. |
| Antigravity không đọc được clip qua URL | Đảm bảo toàn bộ clip đã được tải dưới dạng file thật vào thư mục slot trên Drive. |

---

## 7. Cấu hình riêng của từng kênh (lấy từ bước setup)

| Cấu hình | Mục đích |
|---|---|
| Tài khoản Gemini của kênh | Viết kịch bản bằng model Hydrogen High |
| Profile giọng Voice Studio của kênh | Tạo giọng đọc đồng nhất xuyên suốt các video của kênh |
| Bộ ảnh nhân vật cố định của kênh | Giữ hình ảnh nhân vật đồng nhất khi tạo clip Flow |
| Danh sách sản phẩm trong Showcase | Đảm bảo sản phẩm đã sẵn sàng gắn giỏ hàng trước khi sản xuất |
| Thư mục Google Drive của kênh | Lưu source và file bàn giao theo từng slot |
| Quy chuẩn riêng của kênh (nếu có) | Tùy biến từ vựng, giọng điệu theo định hướng thương hiệu |

**Nguyên tắc bảo mật:** Không lưu thông tin đăng nhập, mã xác thực hay khóa bí mật vào bất kỳ file skill nào.

---

## 8. Lịch sử phiên bản

- **v2 (bản chuẩn hóa an toàn ngôn từ):** Giữ nguyên toàn bộ quy trình sáng tạo và thông số kỹ thuật (AIDA ~40s, khoảng giá ước lượng v4, Voice Studio tags, Remotion + Editfortiktok), đồng thời viết lại văn phong theo chuẩn tài liệu minh bạch để tương thích tốt với cơ chế kiểm duyệt an toàn của AI Agent.

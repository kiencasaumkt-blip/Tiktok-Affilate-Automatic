---
name: tiktok-nhan-vat-giong-doc
description: Nhân vật cố định + giọng đọc cho kênh TikTok Shop Affiliate — xin khách đủ 10 ảnh 10 góc khác nhau của nhân vật (đúng chuẩn, đủ quyền), Character Lock xuyên suốt mọi video (không đổi nhân vật), giọng đọc khớp giới tính nhân vật (nam → giọng nam, nữ → giọng nữ), clone giọng 1 lần bằng Voice Studio, giọng có cảm xúc/nhấn nhá/ngắt nghỉ theo kịch bản tagged (lệnh Voice Studio, cấm tag ElevenLabs/SSML), chuẩn âm thanh −16 LUFS / true peak ≤ −1 dBTP, backup giọng trên Drive. Dùng lúc setup kênh mới và trước mỗi video (kiểm tra nhân vật + giọng trước khi dựng). Đầu ra: bộ 10 ảnh nhân vật đã duyệt + giọng clone đã xác minh + phiếu nhân vật/giọng.
---

# NHÂN VẬT CỐ ĐỊNH + GIỌNG ĐỌC — TikTok Shop Affiliate

> **Skill này là bước nền tảng của Quy trình sản xuất — nhân vật và giọng đọc là "bộ mặt" và "tiếng nói" của kênh.**
> Nhân vật cố định xuất hiện trong mọi video (người xem nhận ra kênh ngay khi thấy mặt). Giọng đọc cố định đọc mọi video (người xem nhận ra kênh ngay khi nghe giọng). Đổi nhân vật hoặc đổi giọng giữa chừng = mất nhận diện kênh, mất lòng tin người xem.
> Chỉ làm theo workflow mới nhất. Workflow cũ (dùng nhân vật khác nhau mỗi video, dùng giọng TTS/Flow, giọng không khớp giới tính nhân vật, giọng đọc đều đều không cảm xúc) đã bị thay thế hoàn toàn — không dùng nữa.
> Skill này KHÔNG chứa bất kỳ thông tin tài khoản nào của khách hàng (không tên tài khoản TikTok, không email Google, không mật khẩu, không voice clone ID/tên, không file nhân vật, không Drive). Các giá trị thuộc về tài khoản được liệt kê ở mục 10 — lấy từ khách hàng lúc setup, không có sẵn trong skill.

---

## 0. Mục đích và vị trí trong workflow

### 0.1. Bước này làm gì
Thiết lập 2 thứ cố định cho kênh, dùng xuyên suốt mọi video:
1. **Nhân vật cố định** — 1 người duy nhất (10 ảnh 10 góc), xuất hiện trong mọi video, không đổi.
2. **Giọng đọc cố định** — 1 giọng duy nhất (clone 1 lần, khớp giới tính nhân vật), đọc mọi video, có cảm xúc/nhấn nhá/ngắt nghỉ.

### 0.2. Khi nào chạy bước này
- **Lúc setup kênh mới:** xin khách 10 ảnh nhân vật + mẫu giọng → duyệt → lưu → clone giọng → xác minh. Làm 1 lần duy nhất lúc setup.
- **Trước mỗi video:** kiểm tra nhanh nhân vật + giọng (mục 3.4, 6.4) — nhân vật đúng không, giọng đúng không, có bị đổi nhầm không.
- **Khi nhân vật/giọng gặp lỗi:** Flow chặn ảnh neo, mặt nhân vật bị đổi, giọng không có trên VM mới, giọng nghe khác giọng gốc → xử lý theo mục 8.

### 0.3. Đầu vào của bước này (phải có đủ mới làm)
| Đầu vào | Lấy ở đâu | Ghi chú |
|---|---|---|
| 10 ảnh nhân vật (10 góc khác nhau) | Khách gửi (mục 2) | Cùng 1 người, cùng trang phục/tóc/trang điểm, đủ quyền sử dụng |
| Phiếu nhân vật (mô tả ngoại hình) | Khách điền (mục 2.5) | Tóc, trang phục, phụ kiện, độ tuổi, phong cách — để AI giữ nhất quán |
| Mẫu giọng (đoạn audio sạch ~10–30s + văn bản) | Khách gửi (mục 4) | Giọng khớp giới tính nhân vật; đoạn mẫu sạch (không nhạc nền, không tiếng ồn) |
| Phiếu giọng (mô tả giọng) | Khách điền (mục 4.3) | Giới tính, vùng miền/giọng địa phương, độ tuổi, tông giọng, tốc độ |
| Voice Studio đã cài trong Antigravity | Setup (xem skill Làm Antigravity) | Để clone giọng và tạo giọng đọc cho video |

### 0.4. Đầu ra của bước này
| Đầu ra | Vị trí | Ghi chú |
|---|---|---|
| Bộ 10 ảnh nhân vật đã duyệt | Folder nhân vật trên Drive + folder local | Đặt tên theo quy ước mục 2.4 |
| Phiếu nhân vật | Cùng folder nhân vật | Mô tả ngoại hình đầy đủ |
| Giọng clone đã xác minh | Voice Studio (profile giọng) + folder backup giọng trên Drive | Ref-audio + ref-text + tên/ID profile |
| Phiếu giọng | Cùng folder backup giọng | Mô tả giọng đầy đủ |

### 0.5. Quy tắc làm việc của bước này
- **1 kênh = 1 nhân vật + 1 giọng** — không đổi nhân vật, không đổi giọng giữa chừng.
- **Giọng khớp giới tính nhân vật** — nhân vật nữ → giọng nữ; nhân vật nam → giọng nam (mục 7).
- **Giọng phải có cảm xúc** — nhấn nhá, ngắt nghỉ, tốc độ phù hợp ngữ nghĩa (mục 5). Giọng đọc đều đều không cảm xúc là lỗi.
- **Không dùng mặt/giọng người thật khi chưa được phép** — ảnh nhân vật phải đủ quyền (mục 2.3); giọng clone phải từ mẫu giọng của chính khách/người đã đồng ý (mục 4.2).
- **Không dùng ảnh/video của người nổi tiếng** — Flow chặn mặt người nổi tiếng (chính sách celebrity); không dùng ảnh trẻ em.

---

## 1. Tổng quan — vì sao nhân vật và giọng phải cố định

### 1.1. Nhân vật cố định là gì
- **1 người duy nhất** xuất hiện trong mọi video của kênh — cùng khuôn mặt, cùng kiểu tóc, cùng phong cách trang phục.
- Người xem lướt TikTok: thấy mặt nhân vật là nhận ra kênh ngay (dù chưa đọc tên kênh). Đó là nhận diện thương hiệu của kênh.
- **Đổi nhân vật giữa chừng = mất nhận diện** — người xem tưởng kênh khác, không nhớ kênh, không follow, không mua.

### 1.2. Giọng đọc cố định là gì
- **1 giọng duy nhất** đọc mọi video của kênh — cùng giọng, cùng tông, cùng tốc độ, cùng cảm xúc.
- Người xem nghe giọng là nhận ra kênh ngay (dù chưa nhìn màn hình). Đó là nhận diện âm thanh của kênh.
- **Đổi giọng giữa chừng = mất nhận diện** — người xem tưởng video của kênh khác.

### 1.3. Nhân vật + giọng phải khớp nhau
- Nhân vật nữ → giọng nữ. Nhân vật nam → giọng nam. (Xem chi tiết mục 7.)
- **Giọng không khớp nhân vật là lỗi nghiêm trọng** — video có mặt nữ nhưng giọng nam (hoặc ngược lại) thì người xem thấy "sai sai", không tin video, không mua.
- Ngoại hình nhân vật và giọng đọc cùng tạo ra "con người" của kênh — phải nhất quán.

---

## 2. Nhân vật — xin khách đủ 10 ảnh, 10 góc khác nhau

### 2.1. Xin khách gửi 10 ảnh — nói thế nào
Gửi khách yêu cầu sau (nguyên văn, chỉ thay [tên kênh] nếu cần):

> "Để làm video cho kênh, mình cần bạn gửi đủ **10 ảnh của nhân vật, 10 góc khác nhau** (cùng 1 người, cùng trang phục/tóc/trang điểm trong cả 10 ảnh). 10 góc cần có:
> 1. Chính diện nhìn thẳng camera (ảnh neo chính)
> 2. Chính diện, cười nhẹ (ảnh neo phụ — dùng khi ảnh neo chính bị chặn)
> 3. Nhìn xuống (đang cầm/xem sản phẩm)
> 4. Nhìn xuống, góc khác
> 5. Nghiêng 3/4 bên trái
> 6. Nghiêng 3/4 bên phải
> 7. Cận mặt (close-up — dùng cho cảnh hook 0–3s)
> 8. Nửa người (upper body — dùng cho cảnh demo)
> 9. Tay cầm sản phẩm (tay + sản phẩm rõ)
> 10. Biểu cảm tự nhiên / cười (dùng cho cảnh vui, cảnh kết)
> Yêu cầu ảnh: rõ nét, đủ sáng, không mờ, không filter nặng, không có người khác trong ảnh, không logo/watermark của thương hiệu khác. Ảnh phải là ảnh của chính bạn (hoặc người đã đồng ý cho dùng) — không dùng ảnh người nổi tiếng, không dùng ảnh trẻ em."

### 2.2. 10 góc — dùng để làm gì trong video
> **Ghi chú:** bảng góc dưới đây là **MẪU GENERIC cho kênh mới** (góc nào dùng để làm gì trong video) — không phải mapping ảnh của một kênh cụ thể nào. Số thứ tự/góc trong bảng là quy ước chung; khách tự điền bộ ảnh của kênh mình theo bảng này.
| # | Góc | Dùng khi nào |
|---|---|---|
| 01 | Chính diện nhìn thẳng camera | **Ảnh neo chính** — dùng trong mọi prompt Flow (Character Lock). Cảnh mở đầu, cảnh nhân vật nói. |
| 02 | Chính diện, cười nhẹ | **Ảnh neo phụ** — dùng khi ảnh neo chính bị Flow chặn (chính sách celebrity) hoặc cần biểu cảm khác. |
| 03 | Nhìn xuống (cầm/xem sản phẩm) | Cảnh nhân vật xem/sờ sản phẩm, cảnh demo chi tiết. |
| 04 | Nhìn xuống, góc khác | Cảnh demo thứ 2 (đổi góc để video không đơn điệu). |
| 05 | Nghiêng 3/4 bên trái | Cảnh chuyển góc, cảnh nhân vật quay sang nhìn sản phẩm. |
| 06 | Nghiêng 3/4 bên phải | Cảnh chuyển góc (đối xứng với góc 05). |
| 07 | Cận mặt (close-up) | **Cảnh hook 0–3s** — mặt nhân vật to, rõ, giữ chân người xem. |
| 08 | Nửa người (upper body) | Cảnh demo (nhân vật + sản phẩm cùng khung hình). |
| 09 | Tay cầm sản phẩm | Cảnh tay demo sản phẩm (không cần mặt — dùng khi cần tập trung vào sản phẩm). |
| 10 | Biểu cảm tự nhiên / cười | Cảnh vui, cảnh kết (kêu gọi hành động với nụ cười). |

- **Không có góc 90° (profile hoàn toàn), không có góc sau lưng, không có toàn thân** — video 9:16 dạng close-up demo sản phẩm không dùng các góc đó; nếu khách gửi thêm các góc này thì lưu riêng (không đưa vào bộ 10 chính), chỉ dùng khi đã xác minh AI giữ đúng mặt ở góc đó.
- **Tối thiểu (nếu khách chưa gửi đủ 10):** bắt buộc phải có **2 ảnh neo (01 + 02) + 1 ảnh nhìn xuống (03) + 1 ảnh cận mặt (07)** = 4 ảnh. Có 4 ảnh này thì sản xuất được (hạn chế góc); các góc còn lại bổ sung sau. **Nhưng vẫn yêu cầu khách gửi đủ 10** — 4 ảnh chỉ là mức tối thiểu để không dừng sản xuất.

### 2.3. Yêu cầu chất lượng ảnh (bắt buộc)
| Yêu cầu | Nội dung |
|---|---|
| **Cùng 1 người** | Cả 10 ảnh phải là cùng 1 người (cùng khuôn mặt). Khác người = khác nhân vật. |
| **Cùng trang phục/tóc/trang điểm** | Cả 10 ảnh cùng trang phục, cùng kiểu tóc, cùng trang điểm. Đổi trang phục/tóc = AI hiểu là nhân vật khác (mặt có thể bị đổi theo). |
| **Rõ nét, đủ sáng** | Ảnh sắc nét, đủ sáng, không mờ, không tối, không cháy sáng. Ảnh mờ/tối thì Flow tạo clip mờ theo. |
| **Không filter nặng** | Không filter làm đổi màu da, đổi khuôn mặt, làm mờ da quá mức. Filter nhẹ (sáng da vừa phải) được chấp nhận. |
| **Không có người khác** | Mỗi ảnh chỉ có 1 người (nhân vật). Có người khác trong ảnh thì AI có thể lấy nhầm mặt người khác. |
| **Không logo/watermark** | Không logo/watermark của thương hiệu khác trong ảnh. |
| **Độ phân giải** | Ảnh JPG/PNG, cạnh ngắn tối thiểu 1080px (đủ cho video 1080x1920). Ảnh nhỏ hơn thì clip bị mờ. |
| **Hướng ảnh** | Ưu tiên ảnh dọc (portrait) — video 9:16 dọc; ảnh ngang vẫn dùng được nhưng phải crop (mất một phần ảnh). |

### 2.4. Quyền sử dụng ảnh (bắt buộc — không đủ quyền thì không dùng)
- Ảnh phải là ảnh của **chính khách** (khách tự chụp/gửi ảnh của mình) **hoặc** ảnh của người đã **đồng ý bằng văn bản** cho khách dùng làm nhân vật video bán hàng.
- **Không dùng ảnh người nổi tiếng** — Flow chặn mặt người nổi tiếng (chính sách celebrity): clip bị chặn, phải đổi ảnh neo, tốn thời gian.
- **Không dùng ảnh trẻ em** (dưới 18 tuổi) — cấm tuyệt đối.
- **Không dùng ảnh lấy từ mạng** (ảnh người lạ, ảnh stock có mặt người) khi chưa có quyền sử dụng thương mại.
- **Nhân vật AI (tạo bằng AI):** được dùng nếu khách sở hữu quyền sử dụng hình ảnh đó (tự tạo bằng tài khoản của mình, không dùng ảnh AI của người khác).
- **Ghi quyền sử dụng vào phiếu nhân vật** (mục 2.5): ảnh của ai, ai đồng ý, đồng ý dùng vào mục đích gì (video bán hàng TikTok Shop).

### 2.5. Phiếu nhân vật (điền lúc setup, lưu cùng folder nhân vật)
| Mục | Điền gì | Ví dụ (mẫu điền — không phải dữ kiện thật) |
|---|---|---|
| Tên nhân vật (mã) | Mã ngắn để gọi nhân vật trong prompt (ví dụ: NV, CHAR1) | NV |
| Giới tính | Nữ / Nam | Nữ |
| Độ tuổi (nhìn) | Khoảng tuổi nhân vật nhìn như bao nhiêu | 25–35 |
| Tóc | Kiểu tóc, màu tóc, độ dài | Tóc dài, màu đen, buộc nửa |
| Trang điểm | Kiểu trang điểm cố định trong 10 ảnh | Tự nhiên, nhẹ nhàng |
| Trang phục | Trang phục cố định trong 10 ảnh | Áo blouse sáng màu |
| Phụ kiện đặc trưng | Phụ kiện nhận diện (nếu có) | Kẹp tóc đơn giản |
| Phong cách | Phong cách tổng thể | Nhẹ nhàng, tự nhiên |
| Quyền sử dụng | Ảnh của ai, ai đồng ý | Ảnh của chính khách |
| Ngày duyệt | Ngày duyệt bộ 10 ảnh | [điền ngày] |

- **Phiếu nhân vật là "hợp đồng" về ngoại hình** — mọi clip Flow/Antigravity phải giữ đúng mô tả trong phiếu này. Clip nào sai phiếu (đổi tóc, đổi trang phục, đổi mặt) thì QC FAIL.
- **Không ghi thông tin tài khoản vào phiếu nhân vật** — phiếu chỉ có mô tả ngoại hình + quyền sử dụng, không có tên tài khoản TikTok, email, mật khẩu.

### 2.6. Đặt tên file ảnh + lưu trữ
> **Ghi chú:** quy ước tên file `[mã-nhân-vật]-NN` dưới đây là **MẪU GENERIC cho kênh mới** — `[mã-nhân-vật]` do khách đặt lúc setup (ví dụ: NV). Đây không phải tên file nhân vật thật của bất kỳ kênh cụ thể nào; không copy tên file nhân vật của kênh khác sang kênh này.
- **Tên file:** `[mã-nhân-vật]-01.png` … `[mã-nhân-vật]-10.png` (ví dụ: mã "NV" thì file là `NV-01.png` … `NV-10.png`; số 01–10 khớp với bảng góc mục 2.2).
- **Giữ nguyên định dạng gốc** (JPG/PNG) — không đổi định dạng khi lưu.
- **Lưu ở 2 nơi:** folder nhân vật trên Drive (bản chính, chia sẻ cho Antigravity) + folder local (bản sao, để kiểm tra + cấp file cho trình duyệt khi cần).
- **Script `scripts/check-character.py`** kiểm tra bộ 10 ảnh đã đủ và đúng chuẩn chưa (xem mục 9).
- **Không lưu ảnh nhân vật của kênh này vào folder của kênh khác** — mỗi kênh có folder nhân vật riêng, không dùng chung (không copy nhân vật kênh này sang kênh khác).

---

## 3. Character Lock — dùng nhân vật trong sản xuất (không đổi nhân vật)

### 3.1. Character Lock là gì
- **Character Lock = khóa nhân vật:** mọi clip, mọi video đều dùng **cùng 1 nhân vật** (cùng mặt, cùng tóc, cùng trang phục) — AI không được tự đổi mặt/tóc/trang phục.
- Trong prompt Flow: dùng **Product Lock + Context Lock nguyên văn** + **ảnh neo nhân vật** trong mọi cảnh có người (xem skill Làm video bằng Flow).
- **Ảnh neo = ảnh 01 (chính diện nhìn thẳng camera)** — dùng làm ảnh tham chiếu chính cho mọi cảnh có nhân vật.

### 3.2. Quy tắc dùng nhân vật trong video
| Quy tắc | Nội dung |
|---|---|
| **Ít nhất 1 cảnh mặt rõ / video** | Mỗi video phải có ít nhất 1 cảnh mặt nhân vật rõ (để người xem nhận ra kênh). |
| **Cảnh có người dùng ảnh neo** | Cảnh nào có nhân vật thì dùng ảnh neo (01, hoặc 02 khi cần) làm tham chiếu — không dùng ảnh khác làm neo. |
| **Cảnh chỉ có sản phẩm không cần mặt** | Cảnh demo sản phẩm (không có người) thì không cần nhân vật — dùng ảnh hero/PDP. |
| **Không đổi nhân vật giữa video** | Trong 1 video, nhân vật phải là cùng 1 người từ đầu tới cuối (không cảnh đầu mặt này, cảnh sau mặt khác). |
| **Không thêm người khác** | Video chỉ có 1 nhân vật (không thêm người thứ 2 vào cảnh). |
| **Không dùng góc chưa xác minh** | Không dùng góc 90° / sau lưng / toàn thân trừ khi đã xác minh AI giữ đúng mặt ở góc đó (mục 2.2). |

### 3.3. Khi Flow chặn ảnh neo (chính sách celebrity)
- **Dấu hiệu:** Flow báo ảnh neo bị chặn (celebrity policy / chính sách người nổi tiếng) — clip không tạo được.
- **Xử lý:**
  1. **Thử lại 1 lần** với cùng ảnh neo (đôi khi Flow chặn nhầm, thử lại thì qua).
  2. Nếu vẫn bị chặn: **đổi sang ảnh neo phụ (02 — chính diện, cười nhẹ)** và thử lại.
  3. Nếu cả 2 ảnh neo đều bị chặn: **báo lại** — ghi rõ ảnh nào bị chặn, lỗi gì. Không tự đổi sang ảnh người khác (đổi người = đổi nhân vật = vi phạm Character Lock).
  4. **Ghi cờ vào manifest-flow.md** (ví dụ: "C5: đổi sang ảnh neo phụ do ảnh chính bị chặn") — để Antigravity + Final-QC biết.
- **Nguyên nhân thường gặp:** ảnh nhân vật giống người nổi tiếng (AI nhận nhầm), hoặc ảnh quá giống ảnh stock nổi tiếng. Giải pháp lâu dài: dùng ảnh neo khác (góc khác, biểu cảm khác) đã duyệt.

### 3.4. Kiểm tra nhân vật trong từng clip (lúc duyệt clip Flow + lúc Final-QC)
| Kiểm tra | Cách làm | FAIL khi... |
|---|---|---|
| **Đúng mặt** | So sánh mặt trong clip với ảnh neo (01/02) | Mặt khác ảnh neo (mặt bị đổi, mặt người khác) |
| **Đúng tóc/trang phục** | So sánh tóc/trang phục trong clip với phiếu nhân vật | Tóc/trang phục khác phiếu (AI tự đổi) |
| **Không mặt biến dạng** | Xem clip: mặt có bị méo, mắt/miệng lệch, tay thừa ngón? | Mặt biến dạng, tay chân dị dạng |
| **Không có người thừa** | Đếm người trong clip | Có người thứ 2 xuất hiện |
| **Không nói/lip-sync** | Xem clip: nhân vật có mấp máy môi nói không? | Nhân vật nói/lip-sync (clip Flow không có lời thoại — giọng đọc do Voice Studio tạo sau) |

- **Clip nào FAIL 1 trong các mục trên thì loại clip đó** (tạo lại hoặc dùng ảnh PDP/cảnh thật thay thế — xem skill Làm video bằng Flow).
- **Kiểm tra bằng mắt** — không có script tự động kiểm tra mặt; phải xem từng clip.

---

## 4. Giọng đọc — clone 1 lần, dùng cho mọi video

### 4.1. Clone giọng là gì
- **Clone giọng = tạo bản sao giọng nói** bằng Voice Studio: đưa 1 đoạn giọng mẫu (~10–30s) vào Voice Studio → Voice Studio học giọng đó → tạo được giọng đọc mới (đọc bất kỳ văn bản nào bằng đúng giọng đó).
- Clone **1 lần duy nhất** lúc setup → dùng giọng đã clone cho mọi video (không clone lại cho từng video).
- Giọng clone lưu thành **profile giọng** trong Voice Studio (có tên profile + ID profile).

### 4.2. Mẫu giọng — xin khách gửi đoạn mẫu (bắt buộc)
Gửi khách yêu cầu sau (nguyên văn, chỉ thay [tên kênh] nếu cần):

> "Để làm giọng đọc cho kênh, mình cần bạn gửi **1 đoạn audio mẫu giọng, khoảng 10–30 giây**, đọc 1 đoạn văn bản bất kỳ bằng giọng tự nhiên của bạn (giọng bạn muốn dùng cho video). Yêu cầu đoạn mẫu: **sạch** (không nhạc nền, không tiếng ồn, không tiếng quạt/điều hòa), giọng rõ, tốc độ tự nhiên (không đọc quá nhanh, không đọc quá chậm). Kèm theo **văn bản đúng từng chữ** của đoạn mẫu (để kiểm chứng giọng sau khi clone). Đoạn mẫu phải là giọng của chính bạn (hoặc người đã đồng ý cho dùng giọng) — không dùng giọng người nổi tiếng, không dùng giọng trẻ em."

| Yêu cầu đoạn mẫu | Nội dung |
|---|---|
| **Độ dài** | ~10–30 giây (đủ để Voice Studio học giọng; ngắn hơn 10s thì giọng clone kém; dài hơn 30s thì không cần thiết). |
| **Sạch** | Không nhạc nền, không tiếng ồn, không tiếng quạt/điều hòa, không tiếng vang (phòng kín, yên tĩnh). Đoạn mẫu bẩn thì giọng clone sẽ kém. |
| **Giọng rõ** | Giọng rõ, không thì thầm, không hét, không khàn do ốm/mệt. |
| **Tốc độ tự nhiên** | Đọc tốc độ tự nhiên (không đọc quá nhanh, không đọc quá chậm). |
| **Văn bản kèm theo** | Văn bản đúng từng chữ trong đoạn mẫu (để kiểm chứng giọng sau khi clone — xem mục 4.5). |
| **Quyền sử dụng** | Giọng của chính khách (hoặc người đã đồng ý bằng văn bản cho dùng giọng). Không dùng giọng người nổi tiếng, không dùng giọng trẻ em. |

### 4.3. Phiếu giọng (điền lúc setup, lưu cùng folder backup giọng)
| Mục | Điền gì | Ví dụ (mẫu điền — không phải dữ kiện thật) |
|---|---|---|
| Tên profile giọng | Tên profile trong Voice Studio | [tên giọng — khách đặt] |
| Giới tính giọng | Nữ / Nam (phải khớp giới tính nhân vật — mục 7) | Nữ |
| Vùng miền / giọng địa phương | Giọng miền nào (Bắc/Trung/Nam, giọng địa phương nào) | Miền Bắc |
| Độ tuổi giọng | Giọng nghe như bao nhiêu tuổi | 25–35 |
| Tông giọng | Tự nhiên / ấm áp / vui tươi / trầm / ... | Tự nhiên, ấm áp |
| Tốc độ | Nhanh / vừa / chậm (khách thích nhanh — xem mục 5.4) | Nhanh, tự nhiên |
| Quyền sử dụng | Giọng của ai, ai đồng ý | Giọng của chính khách |
| Ngày clone | Ngày clone giọng | [điền ngày] |

### 4.4. Backup giọng (bắt buộc — lưu ngay sau khi clone)
- **Folder backup giọng:** `voice-backup-[tên giọng]` ở folder gốc trên Drive (xem skill Làm Drive mục 10).
- **Nội dung folder backup:**
  | File | Nội dung |
  |---|---|
  | `ref-audio.mp3` | Đoạn giọng mẫu (~10–30s, sạch) — dùng để nạp lại giọng |
  | `ref-text.txt` | Văn bản của đoạn mẫu (đúng từng chữ trong ref-audio) — dùng để kiểm chứng giọng |
  | `profile-info.md` | Tên profile giọng + ID profile (nếu có) + ngày backup |
- **Một giọng chỉ có 1 folder backup** — không tạo nhiều folder backup cho cùng 1 giọng.
- **Backup ngay sau khi clone xong** — không để sau (quên backup thì mất giọng khi VM mới không có giọng).

### 4.5. Kiểm chứng giọng sau khi clone (bắt buộc)
1. Cho Voice Studio đọc thử **1 câu tiếng Việt** (câu bất kỳ, khoảng 5–10 từ) bằng giọng vừa clone.
2. **Nghe thử** → so sánh với đoạn mẫu gốc (ref-audio):
   - Giọng có giống giọng gốc không? (cùng tông, cùng âm sắc)
   - Giới tính có đúng không? (nữ thì giọng nữ, nam thì giọng nam)
   - Có rõ không? (không rè, không méo, không robot)
3. **Khớp giọng gốc thì mới dùng** để dựng video. Không khớp thì clone lại (kiểm tra đoạn mẫu có sạch không — đoạn mẫu bẩn thì clone lại từ đoạn mẫu sạch hơn).
4. **Ghi kết quả kiểm chứng vào phiếu giọng** (ngày kiểm chứng, câu thử, kết quả: khớp/không khớp).

---

## 5. Giọng đọc có cảm xúc — nhấn nhá, ngắt nghỉ, tốc độ (bắt buộc)

### 5.1. Vì sao giọng phải có cảm xúc
- Giọng đọc đều đều, không nhấn nhá, không ngắt nghỉ → người xem nghe 3 giây là lướt qua (buồn ngủ, không tin, không mua).
- Giọng có cảm xúc (nhấn từ quan trọng, ngắt nghỉ đúng chỗ, nhanh/chậm theo ngữ nghĩa, cười/thở dài đúng lúc) → người xem nghe hết video, tin sản phẩm, bấm giỏ hàng.
- **Giọng đọc đều đều không cảm xúc là lỗi** — kịch bản nào không có lệnh cảm xúc thì phải thêm lệnh cảm xúc trước khi dựng (xem mục 5.3).

### 5.2. Lệnh cảm xúc Voice Studio — bảng đầy đủ (chỉ dùng các lệnh này)
| Lệnh | Ý nghĩa | Dùng khi nào |
|---|---|---|
| `[pause]` | Ngắt nghỉ ngắn (mặc định) | Ngắt câu, chuyển ý, trước câu quan trọng |
| `[pause 500ms]` | Ngắt nghỉ 0,5 giây | Ngắt nhẹ giữa câu (để người nghe kịp hiểu) |
| `[pause 1.5s]` | Ngắt nghỉ 1,5 giây | Ngắt dài — trước câu hook, trước giá, trước CTA (tạo hồi hộp) |
| `[emphasis]...[/emphasis]` | Nhấn mạnh đoạn trong ngoặc | Nhấn từ/cụm quan trọng (tên sản phẩm, tính năng chính, giá che, CTA) |
| `[slow]...[/slow]` | Đọc chậm đoạn trong ngoặc | Đọc chậm câu quan trọng (tính năng chính, cảnh báo, câu kết) |
| `[fast]...[/fast]` | Đọc nhanh đoạn trong ngoặc | Đọc nhanh câu liệt kê, câu phụ (tạo nhịp nhanh, không buồn ngủ) |
| `[laughter]` | Cười nhẹ | Sau câu hài hước, sau câu đùa (tạo cảm giác vui, thân thiện) |
| `[sigh]` | Thở dài nhẹ | Trước/sau câu "than phiền" về vấn đề (tạo đồng cảm: "dùng cái cũ mệt quá...") |
| **Nhịp câu (dấu câu)** | Dấu chấm/phẩy/chấm than/hỏi tạo nhịp tự nhiên | Viết kịch bản bằng dấu câu đúng ngữ pháp — Voice Studio đọc theo dấu câu |

### 5.3. Cách thêm lệnh cảm xúc vào kịch bản (prompt #2 cho Gemini)
- Sau khi Gemini viết xong kịch bản thường (prompt v3 — xem skill Viết kịch bản), gửi **prompt #2** cho Gemini: thêm lệnh cảm xúc Voice Studio vào kịch bản để giọng đọc compelling, giật gân, hook mạnh.
- **Kịch bản tagged = kịch bản thường + lệnh cảm xúc** (cùng nội dung voice, chỉ thêm lệnh).
- **Kiểm tra kịch bản tagged trước khi dựng** (script `scripts/check-tagged.py` trong skill Viết kịch bản + `scripts/check-voice-tags.py` trong skill này — xem mục 9):
  - Nội dung voice tagged phải **giống hệt** nội dung voice thường (chỉ thêm lệnh, không đổi chữ, không thêm/bớt câu).
  - Lệnh phải **cân bằng** (mở `[emphasis]` thì phải có đóng `[/emphasis]`).
  - **Không dùng tag ElevenLabs** (`[excited]`, `[whispers]`, `[happy]`, ...) — các tag này Voice Studio không hiểu, sẽ **đọc to thành tiếng** (người xem nghe thấy "[excited]" trong video).
  - **Không dùng SSML** (`<speak>`, `<prosody>`, ...) — Voice Studio không hiểu SSML.

### 5.4. Mật độ lệnh cảm xúc — bao nhiêu là đủ
| Mức | Số lệnh / kịch bản ~40s (~110 từ) | Đánh giá |
|---|---|---|
| **Quá ít (0–2 lệnh)** | 0–2 lệnh cảm xúc | **Giọng sẽ đều đều, không cảm xúc — LỖI.** Phải thêm lệnh (prompt #2 lại hoặc thêm tay). |
| **Đủ (3–8 lệnh)** | 3–8 lệnh (pause + emphasis + slow/fast + laughter/sigh) | **Tốt** — giọng có nhấn nhá, ngắt nghỉ tự nhiên. |
| **Vừa (9–12 lệnh)** | 9–12 lệnh | Được — giọng giàu cảm xúc, nhưng kiểm tra nghe thử (quá nhiều lệnh có thể nghe giả). |
| **Quá nhiều (>12 lệnh)** | >12 lệnh | **Cảnh báo** — giọng có thể nghe giả/robot (nhấn nhá quá nhiều). Bớt lệnh, giữ lại lệnh quan trọng nhất. |

- **Script `scripts/check-voice-tags.py`** đếm mật độ lệnh cảm xúc và cảnh báo quá ít/quá nhiều (xem mục 9).
- **Quy tắc đặt lệnh:**
  - `[pause]` / `[pause 500ms]` / `[pause 1.5s]` đặt ở **đầu câu** hoặc **giữa câu** (trước từ quan trọng) — không đặt ở cuối câu (cuối câu đã có dấu chấm tạo ngắt tự nhiên).
  - `[emphasis]` bao quanh **từ/cụm quan trọng** (tên sản phẩm, tính năng chính, giá che, CTA) — không bao cả câu dài (nhấn cả câu = không nhấn gì).
  - `[laughter]` / `[sigh]` đặt **sau câu** hài hước / than phiền (không đặt giữa câu).
  - `[slow]` / `[fast]` bao quanh **cụm ngắn** (1 câu hoặc nửa câu) — không bao cả đoạn dài.

### 5.5. Tốc độ giọng đọc — nhanh, tự nhiên, không chậm
- **Khách thích giọng đọc nhanh, tự nhiên — không thích giọng chậm.**
- Tốc độ giọng đọc: **nhanh vừa phải, tự nhiên** (không đọc nhanh tới mức nghe không kịp, không đọc chậm tới mức buồn ngủ).
- Kịch bản ~40s có ~110 từ (tốc độ ~165 từ/phút — nhanh hơn tốc độ đọc thường ~130 từ/phút).
- **Dùng `[fast]` cho câu liệt kê/câu phụ** (tạo nhịp nhanh), **dùng `[slow]` cho câu quan trọng** (để người nghe kịp nhớ) — không đọc chậm toàn bộ kịch bản.
- **Kiểm tra tốc độ bằng tai:** nghe voice master — nếu nghe chậm/buồn ngủ thì yêu cầu Voice Studio đọc nhanh hơn (hoặc thêm `[fast]` vào câu phụ); nếu nghe nhanh tới mức không kịp hiểu thì bớt `[fast]`, thêm `[pause]`.

---

## 6. Giọng đọc trong sản xuất — Voice Studio tạo 100% voice

### 6.1. Voice Studio tạo 100% voice (không dùng giọng khác)
- **BẮT BUỘC dùng skill Voice Studio tạo 100% voice** theo kịch bản đã duyệt (BẢN TAGGED — có lệnh cảm xúc).
- **KHÔNG tham chiếu/bắt chước giọng Flow** — giọng Flow (nếu có trong clip) là giọng AI khác, không phải giọng của kênh. Voice Studio tạo giọng mới hoàn toàn từ giọng đã clone, không bắt chước giọng Flow.
- **KHÔNG dùng giọng TTS khác** (giọng đọc sẵn của CapCut/TikTok/Google TTS) — chỉ dùng giọng Voice Studio đã clone.
- **Một video chỉ có 1 giọng** — không chồng 2 giọng (không để giọng Flow + giọng Voice Studio cùng lúc, không để 2 giọng Voice Studio khác nhau trong 1 video).

### 6.2. Cài Voice Studio + kiểm tra health (trước khi dựng)
- **⛔ CẤM dùng chung conversation:** mỗi video một conversation riêng — tạo conversation MỚI cho video đó, không dùng chung 1 conversation cho nhiều video.
- **⛔ Voice Studio chỉ chạy trong một VM của conversation đó:** Voice Studio cài trong conversation nào thì chỉ dùng trong conversation đó (mỗi conversation = một VM riêng, không chia sẻ). Không dùng Voice Studio của conversation khác.
- Trong conversation Antigravity mới, **cài Voice Studio TRƯỚC TIÊN** (trước khi gửi lệnh dựng).
- **Kiểm tra health:** GET `http://localhost:3900/health` phải trả về `status: "ok"`, và GET `http://localhost:3900/setup/status` phải có `models_ready: true`.
- **Chỉ khi health OK mới dựng.** Không dựng khi Voice Studio chưa sẵn sàng.
- Nếu health FAIL: cài/khởi động lại Voice Studio TRONG conversation đó rồi kiểm tra lại; không mở conversation mới để fix.

### 6.3. Giọng clone không có trên VM mới — nạp lại từ backup
- **Vấn đề:** mỗi conversation Antigravity = VM mới, thư mục giọng trên VM mới không chia sẻ với VM cũ. Giọng đã clone sẵn **không có sẵn** trên VM mới (chỉ có profile demo — giọng tiếng Anh, không dùng được).
- **Giải pháp (nạp lại giọng từ backup):**
  1. Lấy file backup giọng từ folder `voice-backup-[tên giọng]` trên Drive: `ref-audio.mp3` + `ref-text.txt`.
  2. Nạp lại giọng trong conversation mới với **cùng tên profile** như giọng gốc (không đặt tên mới).
  3. **Kiểm chứng bằng câu thử tiếng Việt** (mục 4.5) trước khi dựng.
- **Không clone lại giọng mới cho từng video** — dùng giọng đã clone sẵn (từ backup).

### 6.4. Quy trình tạo voice cho 1 video (trong Antigravity)
1. **Voice Studio TRƯỚC khi chốt timeline** — vì timeline và timestamp chữ phải theo **giọng đọc mới thực tế** (giọng Voice Studio tạo ra), không theo giọng tưởng tượng.
2. Tạo voice từ kịch bản tagged → **lập cue sheet** (bảng cue: câu nào, từ giây nào tới giây nào) → **đo voice thực tế** (thời lượng từng câu) → chỉnh timeline theo voice thực tế.
3. **Lưu voice master, cue sheet, preset, transcript timestamp mới** (transcript có timestamp của giọng mới — dùng cho Final-QC đồng bộ A/V).
4. **Mute TẤT CẢ audio Flow/REAL/cảnh trám; chỉ track Voice Studio, không nhạc/SFX.**
5. **Thiếu Voice Studio hoặc preset hợp lệ thì BLOCKED, không fallback** — không có giọng đọc thì không dựng video.

### 6.5. Chuẩn âm thanh voice
- **Normalize −16 LUFS** (độ lớn trung bình của giọng đọc) — **CHUẨN bắt buộc**.
- **True peak ≤ −1 dBTP** (đỉnh thật không vượt −1 dBTP — tránh vỡ tiếng) — **CHUẨN bắt buộc**.
- −16 LUFS / true peak ≤ −1 dBTP là **chuẩn âm thanh của voice** (không phải "tham khảo") — voice không đạt chuẩn này thì phải normalize lại trước khi dựng.
- **Bitrate audio là việc riêng, không lẫn với chuẩn LUFS/dBTP:** bitrate audio thấp hơn mục tiêu là **NOTE (không phải FAIL)** khi voice nghe rõ và ASR đầy đủ — ghi chú lại, không chặn video vì bitrate thấp.
- **Kiểm tra voice bằng tai:** nghe voice master — voice có rõ không? Có rè/méo không? Có cảm xúc không? Có đúng giọng gốc không? (Nghe bằng tai là kiểm tra quan trọng nhất — số đo LUFS/dBTP xác nhận voice đạt chuẩn kỹ thuật, còn tai xác nhận voice nghe có rõ, có cảm xúc, có đúng giọng gốc không.)

---

## 7. Nhân vật + giọng phải khớp nhau (giới tính + độ tuổi + phong cách)

### 7.1. Quy tắc khớp giới tính (bắt buộc)
| Nhân vật | Giọng đọc | Đúng/Sai |
|---|---|---|
| Nhân vật nữ | Giọng nữ | ✅ ĐÚNG |
| Nhân vật nữ | Giọng nam | ❌ SAI — video có mặt nữ nhưng giọng nam, người xem thấy "sai sai", không tin |
| Nhân vật nam | Giọng nam | ✅ ĐÚNG |
| Nhân vật nam | Giọng nữ | ❌ SAI — video có mặt nam nhưng giọng nữ, người xem thấy "sai sai", không tin |

- **Kiểm tra khớp giới tính trước mỗi video** (lúc chuẩn bị dựng): nhân vật trong video là nam hay nữ? Giọng Voice Studio sẽ dùng là nam hay nữ? Không khớp thì DỪNG, không dựng.
- **Không dùng nhầm giọng của kênh khác** — mỗi kênh có nhân vật + giọng riêng; không copy giọng kênh này sang kênh khác (kể cả khi 2 kênh cùng giới tính nhân vật — giọng mỗi kênh là riêng).

### 7.2. Quy tắc khớp độ tuổi + phong cách (khuyến nghị mạnh)
| Khớp | Nội dung |
|---|---|
| **Độ tuổi** | Giọng nghe như độ tuổi của nhân vật (nhân vật nhìn 25–35 thì giọng nghe 25–35; không dùng giọng nghe như 50 tuổi cho nhân vật 25 tuổi). |
| **Phong cách** | Giọng phù hợp phong cách nhân vật (nhân vật phong cách nhẹ nhàng thì giọng tự nhiên/ấm áp; nhân vật phong cách năng động thì giọng vui tươi/nhanh). |
| **Vùng miền** | Giọng địa phương (nếu có) phù hợp với nhân vật (nhân vật miền Bắc thì giọng miền Bắc; không dùng giọng miền Nam cho nhân vật miền Bắc — trừ khi khách yêu cầu). |

- Khớp độ tuổi/phong cách là **khuyến nghị mạnh** (không phải FAIL cứng như khớp giới tính) — nhưng nếu lệch nhiều (giọng già hơn nhân vật 20 tuổi) thì nên đổi giọng cho khớp.

---

## 8. Lỗi thường gặp + cách xử lý

### 8.1. Lỗi nhân vật
| Lỗi | Dấu hiệu | Xử lý |
|---|---|---|
| **Khách chưa gửi đủ 10 ảnh** | Chỉ có 4–5 ảnh | Làm với mức tối thiểu (2 ảnh neo + 1 nhìn xuống + 1 cận mặt — mục 2.2); đồng thời nhắc khách gửi đủ 10 ảnh còn lại. Không dừng sản xuất vì thiếu ảnh (nếu đã có 4 ảnh tối thiểu). |
| **10 ảnh không cùng 1 người** | Mặt khác nhau giữa các ảnh | Báo khách ngay — yêu cầu gửi lại 10 ảnh cùng 1 người. Không dùng bộ ảnh lẫn nhiều người. |
| **10 ảnh khác trang phục/tóc** | Trang phục/tóc khác nhau giữa các ảnh | Báo khách — yêu cầu gửi lại 10 ảnh cùng trang phục/tóc. Nếu khách không gửi lại được thì chọn 1 bộ trang phục/tóc nhất quán nhất (lấy ảnh cùng trang phục/tóc làm bộ chính, bỏ ảnh khác). |
| **Ảnh mờ/tối/filter nặng** | Ảnh không rõ, tối, filter làm đổi mặt | Yêu cầu khách gửi lại ảnh rõ hơn. Nếu không gửi lại được thì dùng ảnh tốt nhất trong bộ (không dùng ảnh mờ làm ảnh neo). |
| **Flow chặn ảnh neo (celebrity)** | Flow báo ảnh neo bị chặn | Thử lại 1 lần → đổi sang ảnh neo phụ (02) → vẫn chặn thì báo lại (mục 3.3). Không đổi sang ảnh người khác. |
| **Mặt nhân vật bị đổi trong clip** | Mặt trong clip khác ảnh neo | Loại clip đó (tạo lại hoặc dùng ảnh PDP/cảnh thật thay thế). Kiểm tra prompt có dùng đúng ảnh neo không. |
| **Nhân vật nói/lip-sync trong clip Flow** | Nhân vật mấp máy môi nói | Loại clip đó — clip Flow không có lời thoại (giọng đọc do Voice Studio tạo sau). |
| **Ảnh nhân vật không đủ quyền** | Không biết ảnh của ai / chưa được đồng ý | DỪNG — không dùng ảnh khi chưa xác minh quyền (mục 2.4). Yêu cầu khách xác nhận quyền. |

### 8.2. Lỗi giọng đọc
| Lỗi | Dấu hiệu | Xử lý |
|---|---|---|
| **Giọng đều đều, không cảm xúc** | Nghe voice master thấy giọng flat, không nhấn nhá | Kiểm tra kịch bản tagged có đủ lệnh cảm xúc không (mục 5.4 — ít nhất 3 lệnh / 40s). Thiếu lệnh thì thêm lệnh (prompt #2 lại hoặc thêm tay), rồi tạo lại voice. |
| **Giọng sai giới tính nhân vật** | Nhân vật nữ nhưng giọng nam (hoặc ngược lại) | DỪNG, không dựng. Kiểm tra profile giọng Voice Studio đang dùng có đúng giọng của kênh không (có thể Antigravity dùng nhầm profile demo / profile kênh khác). Nạp lại đúng giọng từ backup (mục 6.3). |
| **Giọng không có trên VM mới** | Chỉ có profile demo (giọng tiếng Anh) | Nạp lại giọng từ backup trên Drive (mục 6.3); kiểm chứng bằng câu thử tiếng Việt. |
| **Giọng clone khác giọng gốc** | Nghe voice thử thấy giọng khác đoạn mẫu | Kiểm tra đoạn mẫu có sạch không (đoạn mẫu bẩn thì clone lại từ đoạn mẫu sạch hơn). Kiểm tra tên profile có đúng không (có thể nạp nhầm profile khác). |
| **Hai giọng chồng nhau** | Nghe thấy 2 giọng cùng lúc trong final | QC FAIL — gửi Antigravity fix (mute tất cả audio nguồn, chỉ track Voice Studio). Kiểm tra project/mapping (không chỉ đếm stream). |
| **Giọng có tag ElevenLabs đọc to** | Nghe thấy "[excited]" / "[whispers]" trong video | Kịch bản tagged có tag ElevenLabs — sửa kịch bản (bỏ tag ElevenLabs, chỉ dùng lệnh Voice Studio mục 5.2), tạo lại voice. |
| **Giọng quá chậm / quá nhanh** | Nghe voice master thấy chậm buồn ngủ hoặc nhanh không kịp hiểu | Chậm: thêm `[fast]` vào câu phụ, bớt `[slow]`. Nhanh: bớt `[fast]`, thêm `[pause]`. Tạo lại voice. |
| **Voice Studio health FAIL** | GET /health không trả về "ok" hoặc models_ready không phải true | Cài/khởi động lại Voice Studio TRONG conversation đó rồi kiểm tra lại; không mở conversation mới để fix. |
| **Đoạn mẫu giọng bẩn** | Đoạn mẫu có nhạc nền / tiếng ồn | Yêu cầu khách gửi lại đoạn mẫu sạch (mục 4.2). Không clone từ đoạn mẫu bẩn (giọng clone sẽ kém). |

### 8.3. Lỗi nhân vật + giọng không khớp
| Lỗi | Dấu hiệu | Xử lý |
|---|---|---|
| **Nhân vật nữ + giọng nam (hoặc ngược lại)** | Mặt nữ, giọng nam | DỪNG, không dựng. Nạp lại đúng giọng khớp giới tính (mục 7.1). |
| **Giọng già hơn nhân vật nhiều** | Nhân vật 25 tuổi, giọng nghe như 50 tuổi | Nên đổi giọng cho khớp độ tuổi (mục 7.2). Nếu khách chấp nhận thì dùng tiếp (khuyến nghị, không phải FAIL cứng). |

---

## 9. Script kèm theo

### 9.1. `scripts/check-character.py` — Kiểm tra bộ 10 ảnh nhân vật
- **Dùng để:** kiểm tra folder nhân vật (local) đã đủ 10 ảnh, đúng chuẩn chưa, trước khi đưa vào sản xuất.
- **Kiểm tra:** đủ 10 file ảnh (`[mã]-01` … `[mã]-10` — mã nhân vật do khách đặt, ví dụ `NV`; chấp nhận cả 2 dạng tên file: `[mã]-01.png` và `[mã]01.jpg`); mỗi file là ảnh hợp lệ (định dạng JPG/PNG, mở được, kích thước > 0); cạnh ngắn tối thiểu 1080px (đủ cho video 1080x1920); không có ảnh trùng nhau (cùng SHA256 = cùng 1 ảnh gửi 2 lần); tên file đúng quy ước (số 01–10, không thiếu số, không trùng số); không có file rác (file không phải ảnh, file tạm).
- **Chế độ tối thiểu:** cờ `--min` chỉ kiểm tra bộ 4 ảnh tối thiểu (01, 02, 03, 07 — mục 2.2); không có `--min` thì bắt đủ 10 ảnh.
- **Cách dùng:** `python3 check-character.py /duong/dan/folder-nhan-vat/ [--code NV] [--min-side 1080] [--min]`
- **Kết quả:** PASS / FAIL + liệt kê từng lỗi (thiếu ảnh nào, ảnh nào lỗi, ảnh nào trùng, ảnh nào nhỏ). FAIL thì yêu cầu khách gửi lại / bổ sung ảnh — không đưa bộ ảnh lỗi vào sản xuất.
- **Yêu cầu:** máy đã cài Python + thư viện PIL (Pillow) để đọc kích thước ảnh (`pip install Pillow` nếu chưa có). Nếu không có PIL thì script vẫn kiểm tra được tên file + SHA256 + kích thước file, chỉ bỏ qua kiểm tra kích thước ảnh (pixel).

### 9.2. `scripts/check-voice-tags.py` — Kiểm tra mật độ lệnh cảm xúc trong kịch bản tagged
- **Dùng để:** kiểm tra kịch bản tagged (script-tagged.md) có đủ lệnh cảm xúc để giọng đọc không bị đều đều không, trước khi đưa vào Antigravity.
- **Kiểm tra:** đếm số lệnh cảm xúc ([pause], [emphasis], [slow], [fast], [laughter], [sigh]) trên tổng số từ; mật độ quá ít (0–2 lệnh / ~110 từ) → CẢNH BÁO "giọng sẽ đều đều" (cần thêm lệnh); mật độ quá nhiều (>12 lệnh / ~110 từ) → CẢNH BÁO "giọng có thể nghe giả/robot" (cần bớt lệnh); tag ElevenLabs ([excited], [whispers], [happy], ...) → FAIL (cấm); tag SSML (`<speak>`, `<prosody>`, ...) → FAIL (cấm); tag không cân bằng (`[emphasis]` không có `[/emphasis]`) → FAIL; lệnh `[pause]` ở cuối câu → NOTE (cuối câu đã có dấu chấm tạo ngắt tự nhiên).
- **Cách dùng:** `python3 check-voice-tags.py script-tagged.md [--words 110]`
- **Kết quả:** PASS / FAIL + CẢNH BÁO mật độ + liệt kê từng lỗi (tag cấm nào, tag nào không cân bằng). FAIL (tag cấm / không cân bằng) thì sửa kịch bản trước khi dựng. CẢNH BÁO mật độ thì xem xét thêm/bớt lệnh (không bắt buộc sửa nếu nghe thử giọng đã tốt).
- **Khác với script khác:** `check-tagged.py` (skill Viết kịch bản) kiểm tra CÚ PHÁP tagged (lệnh hợp lệ, cân bằng, nội dung voice giống bản thường); script này kiểm tra MẬT ĐỘ CẢM XÚC (đủ lệnh để giọng không đều đều không, có quá nhiều lệnh không) — dùng cả 2 script cho 1 kịch bản tagged.

### 9.3. Quy tắc dùng script
- Script là **công cụ hỗ trợ kiểm tra kỹ thuật**, không thay thế kiểm tra bằng mắt/tai (xem mặt nhân vật trong clip, nghe giọng đọc — phải làm bằng mắt/tai).
- Chạy `check-character.py` cho **mọi bộ ảnh nhân vật mới** trước khi đưa vào sản xuất — không dùng bộ ảnh chưa kiểm tra.
- Chạy `check-voice-tags.py` cho **mọi kịch bản tagged** trước khi đưa vào Antigravity — không dựng kịch bản chưa kiểm tra lệnh cảm xúc.
- Nếu script báo PASS nhưng kiểm tra bằng mắt/tai phát hiện lỗi (ví dụ: mặt khác ảnh neo, giọng khác giọng gốc, giọng đều đều) thì **kiểm tra bằng mắt/tai thắng** — xử lý theo mục 8.

---

## 10. Cần lấy từ khách hàng lúc setup (không có sẵn trong skill)

Skill này không chứa thông tin tài khoản. Khi setup cho khách hàng mới, lấy các thông tin sau từ khách hàng (chỉ lấy, không ghi sẵn giá trị thật vào skill):

| Thông tin cần lấy | Dùng để làm gì |
|---|---|
| 10 ảnh nhân vật (10 góc khác nhau) | Nhân vật cố định cho mọi video (xem mục 2) |
| Phiếu nhân vật (mô tả ngoại hình) | Để AI giữ đúng ngoại hình nhân vật (xem mục 2.5) |
| Đoạn audio mẫu giọng (~10–30s, sạch) + văn bản của đoạn mẫu | Để clone giọng (xem mục 4.2) |
| Phiếu giọng (mô tả giọng) | Để chọn/kiểm tra giọng đúng (xem mục 4.3) |
| Mã nhân vật (ví dụ: NV) + tên profile giọng | Để đặt tên file ảnh + profile giọng (không ghi sẵn giá trị thật vào skill) |
| Quy tắc riêng của khách hàng (nếu có) | Ví dụ: nhân vật có nhiều hơn 10 góc, giọng đọc chậm hơn bình thường, phong cách khác — ghi đè lên quy tắc mặc định trong skill và ghi rõ đã ghi đè |

**Bảo mật:** không ghi mật khẩu, mã xác minh, hay thông tin đăng nhập vào skill hay bất kỳ file nào của bộ skill. Thông tin đăng nhập chỉ dùng lúc setup qua kênh bảo mật riêng, không lưu trong skill. Ảnh nhân vật và mẫu giọng là tài sản của khách — chỉ dùng cho kênh của khách đó, không chia sẻ cho kênh khác, không đưa vào skill.

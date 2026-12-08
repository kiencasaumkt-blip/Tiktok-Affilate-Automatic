---
name: tiktok-luu-final-dang-bai
description: Lưu final sau khi Antigravity edit xong, chạy Final-QC v4.1 (6 cổng), đăng TikTok gắn giỏ hàng qua TikTok Studio (caption 2–3 dòng, đúng 5 hashtag rộng, nhạc remix Việt/Trung hot trend, giá che v4, AI label KHÔNG tích, branded BẬT, HQ BẬT), xác minh bài đăng và thông báo đúng 1 dòng (quy tắc ban đêm 0h–5h). Dùng khi Antigravity đã bàn giao final.mp4 cho một video. Đầu ra: final đã lưu + phiếu QC ĐẠT trên Drive, video đã đăng có giỏ hàng, link bài đăng đã xác minh, thông báo 1 dòng.
---

# LƯU FINAL — ĐĂNG TIKTOK GẮN GIỎ HÀNG — THÔNG BÁO

> **Skill này là Bước 5 trong Quy trình sản xuất (làm video) — bước cuối cùng trước khi video đến tay người xem.**
> Antigravity dựng xong final.mp4 → lưu final + chạy Final-QC → đăng TikTok gắn giỏ hàng → xác minh → thông báo 1 dòng.
> Chỉ làm theo workflow mới nhất. Workflow cũ (caption dài, hashtag sản phẩm/sale, nhạc phonk, giá chính xác, tích ô AI, đăng khi chưa QC) đã bị thay thế hoàn toàn — không dùng nữa.
> Skill này KHÔNG chứa bất kỳ thông tin tài khoản nào của khách hàng (không tên tài khoản TikTok, không email Google, không mật khẩu, không voice clone, không nhân vật, không Drive). Các giá trị thuộc về tài khoản được liệt kê ở mục 16 — lấy từ khách hàng lúc setup, không có sẵn trong skill.

---

## 0. Mục đích và vị trí trong workflow

### 0.1. Bước này làm gì
Nhận final.mp4 từ Antigravity, lưu đúng chỗ, kiểm tra chất lượng (Final-QC), đăng lên TikTok gắn đúng giỏ hàng, xác minh bài đăng tồn tại, và báo lại cho khách đúng 1 dòng. Đây là bước **quyết định video có đến tay người xem hay không** — làm sai ở đây thì cả ngày sản xuất đổ sông đổ bể (đăng nhầm file, gắn nhầm giỏ, vi phạm chính sách, hoặc không ai biết video đã đăng).

### 0.2. Khi nào chạy bước này
- Sau khi **Antigravity đã bàn giao final.mp4** cho video đó (xem skill Làm Antigravity).
- Chạy **ngay từng video, không chờ cả loạt** — video nào có final thì QC và đăng video đó (không đợi 10 video xong mới đăng).
- Chạy **trước khung giờ đăng** của slot đó (đăng đúng giờ kế hoạch; đăng muộn vẫn được — chất lượng hơn lịch).

### 0.3. Đầu vào của bước này (phải có đủ mới làm)
| Đầu vào | Lấy ở đâu | Ghi chú |
|---|---|---|
| `final.mp4` (Antigravity bàn giao) | Folder slot trên Drive (hoặc link Antigravity trả) | Bản đầu tiên; bản sửa là `final_v02.mp4` |
| Folder slot trên Drive (đủ tài sản) | Drive (xem skill Làm Drive) | Kịch bản, manifest, clip, trám — để đối chiếu khi QC |
| Product ID + SKU hero + giá live | File product.md của slot + Showcase TikTok Studio | Để gắn đúng giỏ, kiểm tra giá che |
| Caption + hashtag + nhạc đã chọn | Người làm đăng bài chuẩn bị trước (mục 6–9) | Chuẩn bị trước khi mở Studio — không nghĩ caption lúc đang đăng |
| Tài khoản TikTok đã đăng nhập Studio | Trình duyệt cloud đã có session (xem mục 11) | **Đăng nhập do khách tự làm qua takeover** |

### 0.4. Đầu ra của bước này
| Đầu ra | Vị trí | Ghi chú |
|---|---|---|
| `final.mp4` + `phieu-qc.md` + `final.srt` + `bang-dong-bo.md` | Folder slot trên Drive | Final đã lưu + phiếu QC ĐẠT + bằng chứng QC |
| Video đã đăng trên TikTok | Kênh TikTok của khách | Có giỏ hàng đúng sản phẩm, caption + hashtag + nhạc đúng quy tắc |
| Link bài đăng đã xác minh | Báo lại (chat) | Link đầy đủ, đã mở kiểm tra tồn tại |
| Thông báo 1 dòng | Chat với khách | Đúng mẫu mục 13 (hoặc im lặng theo quy tắc ban đêm) |

### 0.5. Quy tắc làm việc của bước này
- **Chỉ đăng video ĐẠT Final-QC** — không ĐẠT thì không đăng (mục 3).
- **Tối đa 2 lượt fix tổng / video** (tính cả lượt đã dùng ở Antigravity) — sau 2 lượt vẫn lỗi thì báo lỗi, không đăng (mục 4).
- **An toàn tài khoản trên hết** — trên hoa hồng, doanh thu, view, số lượng. Nếu không xác minh được tính tuân thủ thì không đăng.
- **Một video lỗi không dừng các video khác** — mỗi video QC/đăng độc lập.
- **Thông báo đúng 1 dòng** sau mỗi video đã đăng và đã xác minh (mục 13) — không báo cáo quá trình.
- **Quy tắc ban đêm (0h–5h):** không lỗi thì không nhắn; chỉ nhắn khi có lỗi (mục 13.3).

---

## 1. Tổng quan — luồng làm việc của bước này

| Bước | Làm gì | Kết quả | Không đạt thì... |
|---|---|---|---|
| **1. Lưu final** (mục 2) | Tải final về máy, xác minh kỹ thuật, lưu vào folder slot trên Drive | `final.mp4` đã lưu + SHA256 đã ghi | Tải lại / báo Antigravity render lại |
| **2. Final-QC** (mục 3) | Chạy 6 cổng QC trên final | Phiếu QC `ĐẠT — SẴN SÀNG ĐĂNG` | Fix (mục 4) — tối đa 2 lượt |
| **3. Chuẩn bị đăng** (mục 5–9) | Kiểm tra 6 nhóm trước khi đăng; viết caption, chọn hashtag, nhạc, kiểm tra giá che | Caption + 5 hashtag + nhạc + giỏ hàng đã sẵn sàng | Dừng lại, không đăng |
| **4. Đăng** (mục 10–11) | Upload qua TikTok Studio, gắn giỏ, cài đặt, bấm đăng | Video đã đăng | Xử lý sự cố upload (mục 14) |
| **5. Xác minh + lưu hồ sơ** (mục 12) | Mở link video, kiểm tra tồn tại + giỏ hàng, lưu hồ sơ đăng | Link đã xác minh + hồ sơ đăng đã lưu | Không xác minh được thì không thông báo |
| **6. Thông báo** (mục 13) | Nhắn đúng 1 dòng (hoặc im lặng theo quy tắc ban đêm) | Khách biết video đã đăng | — |

- **Không bỏ bước, không đảo thứ tự** — không đăng khi chưa QC, không thông báo khi chưa xác minh link.
- **Mỗi video làm độc lập** — video này lỗi thì báo lỗi video đó, các video khác vẫn QC/đăng bình thường.

---

## 2. Lưu final sau khi Antigravity edit xong

### 2.1. Tải final về máy + xác minh (bắt buộc — không tin vào báo cáo của Antigravity)
Sau khi Antigravity báo đã xong final, **tải final.mp4 về máy local** (xem skill Làm Drive mục 6 — mở preview trong tab mới rồi bấm "Tải xuống") và xác minh:

| Kiểm tra | Cách làm | Đạt khi... |
|---|---|---|
| **File có trên máy** | `ls -la` | File có, kích thước > 0 (final thường ~50–100 MB) |
| **SHA256** | `sha256sum final.mp4` | Ghi SHA256 vào file theo dõi + phiếu QC (để đối chiếu khi upload lại / khi đăng) |
| **Thông số video** | `ffprobe` (script `scripts/verify-final.py` trong skill Làm Antigravity, hoặc `scripts/check-final-package.py` trong skill này — xem mục 15) | H.264, 1080x1920, 30fps CFR, yuv420p, BT.709, ~15 Mbps VBR, AAC-LC 44.1kHz stereo 192–200kbps, 30–45s, faststart |
| **Decode không lỗi** | `ffmpeg -xerror -i final.mp4 -f null -` | Không báo lỗi decode (file không lỗi, không hỏng) |
| **Xem/nghe final** | Mở video, xem/nghe toàn bộ | Hook rõ, đúng SKU, đúng nhân vật, chữ có Stroke + Shadow, LUT đúng, audio chỉ giọng Voice Studio |

- **Không tin vào lời khai Antigravity thay kiểm tra thực tế** — Antigravity báo "đạt" không có nghĩa là final đạt. Phải tự kiểm tra bằng ffprobe + xem/nghe trên máy.
- **Dùng kết quả đo đã lưu nếu hash đúng file và đủ bằng chứng** — nếu Antigravity đã đo và SHA256 khớp file trên máy thì dùng kết quả đó (không đo lại). Nếu SHA256 không khớp thì đo lại từ đầu.

### 2.2. Đặt tên file final — quy tắc phiên bản
| File | Khi nào dùng |
|---|---|
| `final.mp4` | Bản đầu tiên Antigravity bàn giao (bản đầu tiên đạt QC thì giữ tên này) |
| `final_v02.mp4` | Bản sửa sau Final-QC (lượt fix 1 hoặc 2) — **không ghi đè `final.mp4`** |
| `final_v03.mp4` | (Hiếm — chỉ khi có bản sửa thứ 2 sau QC; vẫn trong 2 lượt fix tổng) |

- **Không ghi đè bản đã duyệt** — bản đã duyệt giữ nguyên, bản sửa lưu tên mới (để so sánh, để quay lại bản cũ nếu bản mới lỗi hơn).
- **Bản lỗi ghi rõ draft/fix** — không đặt tên final cho bản chưa qua QC (ví dụ: `final-draft.mp4`, `final-fix1.mp4` — chỉ đổi thành `final_v02.mp4` khi đã qua QC).

### 2.3. Lưu final vào folder slot trên Drive
- **Lưu final vào đúng folder slot** của video đó trên Drive (folder ngày → folder slot — xem skill Làm Drive mục 2).
- Cách upload: **tải final về máy local → xác minh (mục 2.1) → cấp file local qua `files` → trình duyệt upload lên folder slot** (xem skill Làm Drive mục 5 — quy tắc file-grant).
- **Không upload file trình duyệt tự tải** — Drive từ chối file trình duyệt tự tải (báo "không phải file đã cấp cho task").
- **Lưu cùng final (trong folder slot):** phiếu QC (`phieu-qc.md`), SRT (`final.srt`), bảng đồng bộ (`bang-dong-bo.md`), PDP (ảnh/chụp trang sản phẩm), kịch bản (script.md + script-tagged.md).
- **Mở lại file trên Drive để xác minh** sau khi upload: đúng ID/folder/version, kích thước khớp file local, mở được, phát được. Nếu không xác minh được thì BLOCKED.

### 2.4. Tạo thư mục cho final (khi cần)
- Folder slot đã có sẵn từ bước Drive (folder ngày → folder slot) — **không tạo folder mới cho final** (final nằm trong folder slot, không nằm folder riêng).
- Nếu folder slot chưa có (trường hợp hiếm — video làm ngoài luồng): tạo folder slot theo quy tắc đặt tên trong skill Làm Drive (`video [giờ]`, không hậu tố), rồi mới lưu final.
- **Không tạo folder trùng tên** — kiểm tra trùng tên trước khi tạo (Drive cho phép trùng tên); dùng ID folder để phân biệt.

### 2.5. Hồ sơ final cần lưu (file theo dõi)
Ghi vào file theo dõi của video (hoặc phiếu QC):
- Tên file final + version (`final.mp4` / `final_v02.mp4`)
- Kích thước (byte) + SHA256
- Thời lượng (giây, ghi đến 0,1s)
- Thông số ffprobe (codec, độ phân giải, FPS, bitrate, audio)
- Link Drive của final
- Ngày/giờ Antigravity bàn giao + số render/retry

---

## 3. Final-QC v4.1 — 6 cổng (bắt buộc, làm ngay từng final)

Áp dụng cho mọi video. **Chỉ ĐẠT sau tất cả cổng và xác minh Drive.** Không ĐẠT → không đăng.

Trạng thái video: `CHƯA CÓ FINAL` → `ĐANG QC` → `ĐANG FIX (1/2)` → `BLOCKED` (thiếu quyền/nguồn/công cụ) → `BÁO LỖI` (hết lượt sửa) → **`ĐẠT — SẴN SÀNG ĐĂNG`**.

### 3.1. Cổng 1 — Kỹ thuật (làm trước, rẻ nhất)
Chạy ffprobe trên đúng file final; lưu JSON.
```sh
ffprobe -v error -show_streams -show_format -of json "final.mp4"
ffmpeg -v error -xerror -i "final.mp4" -f null -
```
| Kiểm tra | Đạt khi... |
|---|---|
| Định dạng | MP4, H.264, 1080x1920 (9:16), 30fps CFR, yuv420p, BT.709, SDR |
| Audio | AAC-LC, 44.1kHz, stereo, 192–200kbps, có audio |
| Thời lượng | 30–45s, ghi đến 0,1s |
| Decode | `ffmpeg -xerror` không báo lỗi |
| Tính năng AI | Tắt AI UHD / deblur / optical flow |

- **Audio bitrate dưới mục tiêu là NOTE, không phải FAIL** (khi voice rõ và ASR đầy đủ) — ví dụ: audio 194 kbps (dưới 200 kbps) nhưng voice rõ, ASR đầy đủ → NOTE, không FAIL.
- Dùng script `scripts/verify-final.py` (skill Làm Antigravity) hoặc `scripts/check-final-package.py` (skill này) để kiểm tra tự động.

### 3.2. Cổng 2 — Hình và âm (xem/nghe toàn bộ)
- **Xem/nghe TOÀN BỘ final** ở kích thước đủ đọc — không chỉ thumbnail/keyframe. Ghi mốc lỗi cụ thể (giây nào, lỗi gì).
- Nếu không có khả năng xem/nghe → BLOCKED, không tự xác nhận.
- **Hook 0–3s rõ nhu cầu;** sản phẩm xuất hiện hợp lý; demo dễ hiểu; không khoảng chết, khung đen, cắt vụng, zoom/hiệu ứng gây nhiễu. CTA đúng kịch bản, không ép comment bait.
- **Text bắt buộc theo preset:** HighlightText và SpokenSubtitle căn giữa tuyệt đối x=540, y=390 (highlight) / y=1490 (subtitle), max width 820px; Highlight Be Vietnam Pro ExtraBold 76px (→58px), trắng #FFFFFF, từ khóa vàng #FFD633, Stroke đen 5px, Shadow 0px 4px 6px rgba(0,0,0,0.8); Subtitle Noto Serif Bold 54px (→44px), Stroke đen 4px, Shadow 0px 3px 4px rgba(0,0,0,0.8); **BẮT BUỘC cả Stroke VÀ Shadow cho mọi ký tự (thiếu một trong hai là QC FAIL)**; text render sau LUT; không che mặt/sản phẩm; tránh vùng caption/giỏ hàng/nút phải.
- **LUT Action 5 đúng 35%** (hoặc Action5-35.cube ở 100%) — sai cường độ hoặc áp 2 lần → FAIL.
- **Audio CHỈ Voice Studio** (kiểm tra project/mapping, không chỉ đếm stream); mute hết audio nguồn; không nhạc/SFX; không hai giọng chồng. **Chuẩn âm thanh bắt buộc: normalize −16 LUFS, true peak ≤ −1 dBTP** (không phải "tham khảo" — final không đạt chuẩn này là QC FAIL).
- **Riêng ghi chú về bitrate audio** (xem mục 3.1): audio bitrate dưới mục tiêu 192–200 kbps là **NOTE, không phải FAIL** khi voice rõ và ASR đầy đủ — ghi chú này chỉ áp dụng cho bitrate, **không** áp dụng cho chuẩn −16 LUFS / true peak ≤ −1 dBTP ở trên.
- **Đúng SKU hero; đúng nhân vật cố định của kênh;** không dao/vật sắc/lửa; không mặt/giọng người thật/trẻ em (trừ khi đã xác minh và được phép).

### 3.3. Cổng 3 — Đồng bộ lời-hình (bắt buộc)
- Trích audio → chạy ASR (faster-whisper, script transcribe.py trong thư mục kiểm tra của goal, venv whisper-venv, model faster-whisper-small — **không dùng lệnh `whisper`**) → SRT có timestamp, lưu thành `final.srt` → đối chiếu từng câu với khung hình + transcript Voice Studio.
```sh
ffmpeg -v error -i "final.mp4" -vn -ac 1 -ar 16000 "final-audio.wav"
# chạy transcribe.py (faster-whisper) trên final-audio.wav để ra file final.srt
```
- **Mọi câu thoại phải mô tả đúng thứ đang hiện trên màn hình tại đúng giây đó** (quy tắc đồng bộ A/V).
- Lưu **bảng đồng bộ** (`bang-dong-bo.md`) (start–end | lời ASR đã nghe xác minh | hình thực | subtitle | kết luận/lỗi) — đủ mọi đoạn lời.
- Lưu file SRT (`final.srt`) cạnh final.mp4 trong folder slot.

### 3.4. Cổng 4 — Thương mại và tuân thủ
- Đối chiếu từng cảnh với PDP: đúng loại, kiểu dáng, màu/biến thể và ID giỏ. Không AI biến dạng, giả demo, giả review hoặc giả trải nghiệm.
- Mọi claim có căn cứ đúng SKU; **không tuyệt đối hóa** ("cực kỳ", "số 1", "100%", "tốt nhất", "cam kết"), không hứa kết quả tức thì, không bịa khan hiếm, voucher, đánh giá.
- **Giá chỉ dạng CHE (masked) khi đã xác minh** (mục 8). Kiểm tra lại giá/chiến dịch gần lúc đăng nếu có biến động; bỏ claim/giá sai bằng bản sửa được duyệt.
- Kiểm tra quyền sử dụng footage/nhân vật; yêu cầu nhãn AI và disclosure affiliate theo quy định hiện hành; nếu chưa xác minh yêu cầu quan trọng thì BLOCKED, không tuyên bố tuân thủ tuyệt đối.
- **Cổng tỷ lệ (CHỈ GHI NHẬN — không fail/block vì tỷ lệ):** đo lại T/R/A trên timeline thực của final (theo khung hình, không phải độ dài file nguồn). Ghi T/R/A thực tế + tỷ lệ R/T vào phiếu QC. **KHÔNG có ratio gate:** không có timeline hoặc không xác minh được tỷ lệ thì chỉ ghi rõ CHƯA XÁC MINH tỷ lệ — **không BLOCKED vì lý do tỷ lệ**. Chỉ **BLOCKED khi không xác minh được QUYỀN SỬ DỤNG** footage/nhân vật (hai điều kiện tách riêng: tỷ lệ chỉ ghi nhận, quyền sử dụng mới quyết định BLOCKED).
- Kiểm tra 10 video khác nhau thực chất về góc bán, hook/demo; không ép đủ 2–3 tính năng nếu một lợi ích đã đủ. Event phải có sự kiện thật, thời điểm và lý do phù hợp; không bịa sự kiện.

### 3.5. Cổng 5 — Sửa lỗi và lưu Drive
- Xem mục 4 (vòng sửa lỗi) — tối đa 2 lượt fix tổng.
- Lưu PDP, kịch bản, phiếu QC, SRT (`final.srt`) và bảng đồng bộ (`bang-dong-bo.md`) cạnh final trong folder slot.
- **Mở lại Drive, kiểm tra đúng ID/folder/version, size và phát được;** nếu không xác minh được thì BLOCKED.
- Chỉ tạo bản đăng riêng nếu master vượt giới hạn tải thực tế (mốc cũ khoảng 128 MB, mục tiêu ≤125 MB chỉ khi giới hạn đó còn áp dụng). Giữ nội dung, duration, 1080x1920, 30fps, H.264/AAC-LC 44.1kHz; chỉ nén. Kiểm tra lại decode, hình/âm, chữ và đồng bộ, lưu cạnh master với tên `final-dang-vXX.mp4`. Không xóa master. Nếu không cần nén, dùng master.

### 3.6. Cổng 6 — Báo cáo (phiếu QC)
- Lập **phiếu QC từng video ngay khi QC xong** (theo mẫu phiếu QC — xem mục 3.7).
- Tổng hợp đủ 10 slot kể cả thiếu/fix/lỗi. Không bịa số, không lấy ngày khác thay. Ghi nguồn và thời điểm đo; phân biệt không áp dụng, chưa xác minh, số 0 thật.
- **Nơi lưu — phân biệt rõ:** **phiếu QC từng video lưu trong folder slot** của video đó (xem mục 2.3); **báo cáo tổng hợp 10 slot lưu trong folder ngày** trên Drive. Không lưu phiếu từng video vào folder ngày thay cho folder slot, và không lưu báo cáo tổng hợp vào folder slot.

### 3.7. Nội dung phiếu QC (mỗi video)
- Ngày/slot/loại (Tối ưu hoa hồng hoặc Event); tên sản phẩm, product ID, SKU, link PDP, ID giỏ; nguồn và thời điểm xác minh.
- Giá SKU, điều kiện voucher, tỷ lệ hoa hồng, tiền/đơn (niêm yết hoặc ước tính có công thức); điểm sản phẩm/shop, số đánh giá/đã bán nếu thấy; chiến dịch và điều kiện.
- Bằng chứng nhu cầu/xu hướng, khoảng ngày, số đo, nguồn (video Tối ưu hoa hồng); Event: tên, ngày, lý do phù hợp. Không có bằng chứng ghi rõ.
- Mô hình content, hook/nội dung/nguồn, CTA, kịch bản version; nguồn footage/quyền, ảnh nhân vật nếu có.
- File/version/hash, job ID, Drive folder/link; ffprobe JSON, decode, resolution/fps/codec/pixel format/audio, duration, size, Mbps.
- Kết quả từng cổng (kỹ thuật | hình/subtitle/hook/CTA | audio | nhân vật | đồng bộ ASR | SKU/claim/quyền/nhãn | Drive | bản đăng): mỗi cổng ghi PASS/FAIL/BLOCKED/N/A có lý do, bằng chứng và mốc lỗi.
- Bảng đồng bộ (đủ mọi đoạn lời). Fix 1/2: lỗi, lệnh sửa, file mới, kết quả. Trạng thái cuối; lỗi còn lại; hành động tiếp theo.
- Tài khoản Flow/job, credit trước/sau hoặc chi phí đo được, thời điểm, giây AI đạt; thời gian bắt đầu/kết thúc, phút thao tác/render/chờ nếu đo được; số lần render/fix.

---

## 4. Vòng sửa lỗi (fix) — tối đa 2 lượt tổng / video

### 4.1. Quy tắc fix
- **Tối đa 2 lượt fix tổng cho video** (tính cả lượt đã dùng ở Antigravity nếu cùng chu kỳ) — **không reset khi đổi chat** (đổi conversation Antigravity không reset số lượt fix).
- **Gửi Antigravity một lệnh gom lỗi:** slot, version, timestamp, cổng QC, bằng chứng, kết quả cần sửa — **giữ phần đạt, không tự thay claim/SKU** (chỉ sửa phần lỗi, không sửa phần đã đạt).
- **Kiểm tra lại toàn bộ cổng trên bản mới** (không chỉ kiểm tra phần đã sửa — bản mới có thể lỗi ở phần khác).
- **Tái sử dụng bằng chứng chỉ khi phần tương ứng không đổi** (ví dụ: chỉ sửa chữ thì không cần đo lại audio — nhưng phải kiểm tra lại chữ và LUT).

### 4.2. Khi Antigravity báo lỗi (trong lúc dựng)
- **Mô tả đúng lỗi đó cho Antigravity và bảo nó tự sửa** — không tự sửa thay Antigravity (không sửa file project của Antigravity bằng tay).
- Gửi lỗi đúng nguyên văn (copy lỗi Antigravity báo) + yêu cầu Antigravity tự sửa.
- **Tính vào 2 lượt fix tổng** — mỗi lần Antigravity sửa lỗi là 1 lượt fix.

### 4.3. Hết 2 lượt vẫn lỗi
- **BÁO LỖI, giữ file/log, không đăng** — ghi rõ lỗi còn lại, đã fix 2 lượt, không đăng video này.
- **Các video khác tiếp tục độc lập** — 1 video lỗi không dừng các video khác.
- **Không hạ chuẩn để đủ số lượng** — video lỗi thì báo lỗi, không đăng video lỗi cho đủ 10 video/ngày.
- Thông báo lỗi cho khách (mục 13.4) — báo rõ video nào, lỗi gì, đã fix 2 lượt, không đăng.

---

## 5. Trước khi đăng — kiểm tra 6 nhóm (bắt buộc)

Làm đủ 6 nhóm kiểm tra dưới đây **trước khi bấm đăng**. Nhóm nào không đạt thì **dừng lại, không đăng**.

### 5.1. Kiểm tra video
- [ ] Đúng video của **khung giờ đó** (đúng slot, đúng ngày).
- [ ] Video đã **ĐẠT Final-QC** (trạng thái `ĐẠT — SẴN SÀNG ĐĂNG`).
- [ ] Video **chưa đăng trùng** trong ngày (kiểm tra các bài đã đăng hôm nay).
- [ ] File đạt chuẩn: 1080x1920, 30fps, H.264 + AAC, phụ đề, hook, giọng Voice Studio (track duy nhất).
- [ ] Dùng script `scripts/check-final-package.py` (mục 15) để kiểm tra gói final trước khi đăng.

### 5.2. Kiểm tra sản phẩm và Showcase
- [ ] Sản phẩm trên màn hình là **đúng y hệt sản phẩm sẽ gắn link** (cùng loại, cùng màu, cùng mẫu).
- [ ] Sản phẩm **còn đang bán** (còn hàng, trạng thái đang hoạt động).
- [ ] Sản phẩm **còn đủ điều kiện làm affiliate**.
- [ ] Sản phẩm **đã có trong Showcase** của kênh.
- **Lưu ý quan trọng:** TikTok Studio trên web **KHÔNG thêm được sản phẩm MỚI vào Showcase**. Studio web chỉ tìm được sản phẩm đã có sẵn trong Showcase. Nếu sản phẩm chưa có trong Showcase, **khách phải thêm sản phẩm vào Showcase bằng app TikTok trên điện thoại TRƯỚC KHI đăng**. Chưa thêm thì **không đăng được** — dừng lại, báo khách thêm sản phẩm vào Showcase, rồi đăng sau.

### 5.3. Kiểm tra giá live
- [ ] Kiểm tra **giá live hiện tại** của sản phẩm trong **Showcase của TikTok Studio** (mở trình chọn sản phẩm trong luồng Upload — chỉ hiện sau khi đã chọn file video).
- [ ] **Không kiểm tra giá qua trang sản phẩm (PDP)** — PDP thường bị chặn ở cấp máy chủ ("Request blocked due to unusual activity").
- [ ] **Không viết giá chính xác vào caption** — giá chỉ dùng để **kiểm chứng nội bộ** (tính dạng giá che, xem mục 8).
- [ ] Nếu **khoảng giá che trong video/caption không còn đúng** với giá live thì **bỏ dòng giá đó** (không sửa thành giá khác, chỉ bỏ đi).

### 5.4. Kiểm tra trùng lặp
- [ ] Kiểm tra các bài **đã đăng hôm nay** — video này chưa đăng trùng.
- [ ] Kiểm tra video này **không phải là video cũ đăng lại** (không repost).

### 5.5. Kiểm tra tuân thủ (compliance)
- [ ] Sản phẩm / giỏ hàng / nhãn AI / khai báo đều **xác minh được**.
- [ ] Nội dung video tuân thủ quy tắc chống vi phạm (mục 14.2).
- **Nếu không xác minh được tính tuân thủ thì KHÔNG ĐĂNG — báo khách.**

### 5.6. Kiểm tra đúng tài khoản TikTok (bắt buộc — kiểm tra trước khi đăng)
- [ ] **Đúng kênh TikTok của khách** đang đăng nhập trong TikTok Studio (đối chiếu tên kênh hiển thị trong Studio với tên kênh trong hồ sơ setup — mục 16; không đăng bằng tài khoản/kênh khác).
- [ ] **Showcase đang mở là Showcase của đúng kênh đó** (sản phẩm tìm thấy trong trình chọn sản phẩm thuộc về đúng kênh, đúng shop đã chốt).
- [ ] **Tên kênh trên link bài đăng sau khi đăng** khớp với kênh của khách (kiểm tra lại ở mục 12.1 — nếu link hiện tên kênh khác thì dừng ngay, báo khách, không thông báo).
- **Đăng nhầm kênh = đăng nhầm tài khoản** — video lên kênh khác thì giỏ hàng, hoa hồng và lịch sử kênh đều sai, không sửa được bằng cách sửa caption. Nhóm này kiểm tra **trước khi bấm đăng**, không kiểm tra sau.

---

## 6. Caption — ngắn gọn, giật gân, hài hước

### 6.1. Quy tắc caption (bắt buộc)
| Quy tắc | Nội dung |
|---|---|
| **Độ dài** | **Chỉ 2–3 dòng.** Không dài dòng. |
| **Giọng điệu** | **Giật gân** (sensational) và **hài hước** (funny). |
| **Dòng giá** | Dòng giá che (nếu có) **tính trong 2–3 dòng này** — không viết thêm dòng riêng. |
| **Nội dung** | Tóm tắt thật ngắn, đúng sản phẩm. Đọc kịch bản của video đó để viết caption đúng sản phẩm. |
| **Cấm** | Không viết giá chính xác. Không viết dài dòng, lan man. |

### 6.2. Cách viết caption
- **Dòng 1:** câu hook — giật gân, hài hước, thu hút ngay (có thể là câu hỏi, câu cảm thán, tình huống bất ngờ).
- **Dòng 2:** mô tả ngắn sản phẩm (1 tính năng nổi bật nhất, đúng từng chữ trên trang sản phẩm) + dòng giá che (nếu có).
- **Dòng 3 (nếu cần):** kêu gọi hành động ngắn (ví dụ: "Bấm giỏ hàng góc trái chọn mẫu sớm nha 🛒").
- **Hashtag** đặt ở cuối (cùng dòng cuối hoặc dòng riêng sau caption) — xem mục 7.
- Có thể dùng **emoji** vừa phải (1–3 emoji) để tăng cảm xúc, không lạm dụng.

### 6.3. Ví dụ caption đúng (đã đăng thật)
- **Cốc sứ Noel, góc cà phê sáng:** "Sáng lạnh mà có ly cà phê nóng trong cốc Ông già Noel đỏ chót thì còn gì bằng ☕🎄 Cốc sứ 450ml có nắp + ống hút thủy tinh, kèm hộp quà xịn — chỉ 1xx cá 🐟 Bấm giỏ hàng góc trái chọn mẫu sớm nha 🛒"
- **Cốc sứ Noel, góc quà tặng Giáng sinh:** "Ê khoan! Giáng sinh sắp tới mà chưa biết tặng gì cho đồng nghiệp với hội bạn thân á? 🎄🎁 Cốc sứ Ông già Noel đỏ chót, kèm hộp quà xịn — chỉ 1xx cá 🐟 Bấm giỏ hàng góc trái chọn mẫu sớm nha 🛒"
- **Màng bọc thực phẩm, góc tiện lợi:** "Màng bọc mà cứ phải xé tay thì thôi bỏ đi, dùng cái này rút một phát là xong, gọn cả bếp luôn — Giá chỉ 5x cá 🐟"

### 6.4. Caption SAI (không được làm)
- Caption dài cả đoạn văn, kể lể, lan man (kiểu cũ — đã bỏ).
- Caption viết giá chính xác (ví dụ "chỉ 58.999₫", "giá 126k").
- Caption viết "chỉ còn hơn 50k", "chưa đến 100k" (dạng gợi ý giá bằng số thật — cấm).
- Caption không liên quan đến sản phẩm trong video.

---

## 7. Hashtag — đúng 5 hashtag, rộng, không hashtag sản phẩm

### 7.1. Quy tắc hashtag (bắt buộc)
| Quy tắc | Nội dung |
|---|---|
| **Số lượng** | **ĐÚNG 5 hashtag.** 5 là tối đa TikTok có tác dụng, thêm nữa cũng vô ích. |
| **Loại hashtag** | **RỘNG / BAO QUÁT theo chủ đề đời sống** (đời sống, dọn dẹp, nhà cửa, sắp xếp, mẹo vặt, ...) để người dùng dễ tìm kiếm trúng. |
| **Cấm hashtag tên sản phẩm** | **Không hashtag đúng tên sản phẩm** (không #tên_sản_phẩm, không #tên_shop, không #tên_thương_hiệu). |
| **Cấm hashtag shop/sale** | **Không dùng #TikTokShop, #TikTokShop1212, #SaleToChotNam** hay hashtag sale / linh tinh. |

### 7.2. Hashtag CẤM (không bao giờ dùng)
- `#TikTokShop`
- `#TikTokShop1212`
- `#SaleToChotNam`
- Bất kỳ hashtag nào có tên sản phẩm, tên shop, tên thương hiệu cụ thể.
- Bất kỳ hashtag sale / giảm giá / khuyến mãi nào.

**Lưu ý về đánh đổi:** bỏ hashtag chiến dịch 12.12 nghĩa là **không còn +6% hoa hồng video mới** từ chiến dịch [Siêu sale 12.12]. Đây là lựa chọn đã được khách quyết định — tuân theo, không tự ý thêm lại hashtag chiến dịch.

### 7.3. Ví dụ hashtag theo chủ đề (mỗi ví dụ đúng 5 hashtag)
| Chủ đề / sản phẩm | Hashtag (đúng 5) |
|---|---|
| Hộp vải đựng quần áo, chăn màn | `#doisong #dondep #nhacua #sapxep #meovat` |
| Màng bọc thực phẩm, bếp núc | `#doisong #bep #meovat #giadinh #dondep` |
| Đồ Giáng sinh, quà tặng | `#giangsinh #quatang #donnha #nhacua #meovat` |
| Cà phê sáng, đồ uống | `#doisong #buoisang #thugian #nhacua #meovat` |
| Dọn nhà đón Tết | `#tetduonglich #donnha #bepnha #meovat #doisong` |
| Đèn trang trí | `#giangsinh #noel #trangtri #nhacua #donnha` |

**Lưu ý:** các hashtag như `#mangcom`, `#denled`, `#caphesang`, `#comvanphong` là hashtag gắn với tên/loại sản phẩm cụ thể — **không dùng** (trái quy tắc hashtag rộng ở mục 7.1). Thay bằng hashtag rộng theo chủ đề đời sống như bảng trên (VD màng bọc → `#doisong #bep #meovat #giadinh #dondep`).

### 7.4. Cách chọn hashtag cho một video
1. Xác định **chủ đề đời sống** của video (dọn dẹp, bếp núc, nhà cửa, Giáng sinh, quà tặng, ...).
2. Chọn **5 hashtag rộng** thuộc chủ đề đó — từ ngữ chung chung mà người dùng hay tìm kiếm.
3. **Không** chọn hashtag trùng tên sản phẩm, tên shop, tên thương hiệu.
4. **Không** thêm hashtag thứ 6 dù có nghĩ ra thêm hashtag hay.
5. Dùng script `scripts/check-caption.py` (skill Quy trình đăng bài) để kiểm tra trước khi bấm đăng.

---

## 8. Giá che — Masked Price v4 (bắt buộc)

### 8.1. Quy tắc giá che
- **Không bao giờ viết giá chính xác** trong voice, text trên màn hình, caption.
- Giá **70.000–99.000₫**: chỉ nói **"vài chục nghìn"** / **"mấy chục nghìn"**, **không con số**.
- Giá khác: **chữ số đầu + "x" / "xx"**:
  - 178.000₫ → **"chỉ 1xx cá"**
  - 56.000₫ → **"5x cá"**
  - 234.000₫ → **"2xx cá"**
- **Cấm:** "chỉ còn hơn / chỉ hơn / còn hơn + số", "chưa đến XXX cá" với XXX là số cụ thể.
- Dạng che là **gợi ý khoảng giá**, không phải số cụ thể trên trang sản phẩm. TikTok không quét khớp giá với dạng che.

### 8.2. Bảng tra cứu dạng giá che
| Giá live | Dạng che đúng | Cách tính |
|---|---|---|
| 39.000₫ | "3x cá" | Chữ số đầu (3) + "x" |
| 56.000₫ | "5x cá" | Chữ số đầu (5) + "x" |
| 58.999₫ | "5x cá" | Chữ số đầu (5) + "x" |
| 69.000₫ | "6x cá" | Chữ số đầu (6) + "x" |
| 70.000–99.000₫ | "vài chục nghìn" | **Không con số** |
| 98.010₫ | "vài chục nghìn" | 70–99k → không con số |
| 109.000₫ | "1xx cá" | Chữ số đầu (1) + "xx" |
| 126.000₫ | "1xx cá" | Chữ số đầu (1) + "xx" |
| 178.000₫ | "1xx cá" | Chữ số đầu (1) + "xx" |
| 199.949₫ | "1xx cá" | Chữ số đầu (1) + "xx" |
| 234.000₫ | "2xx cá" | Chữ số đầu (2) + "xx" |

**Quy tắc nhớ:**
- Giá **dưới 100.000₫** (nhưng ngoài khoảng 70–99k): chữ số đầu + **"x"** (1 chữ x).
- Giá **từ 100.000₫ trở lên**: chữ số đầu + **"xx"** (2 chữ x).
- Giá **70.000–99.000₫**: chỉ nói "vài chục nghìn" / "mấy chục nghìn", **không con số**.

### 8.3. Kiểm tra lại giá live trước khi đăng
- **Kiểm tra lại giá live ngay trước khi đăng** (trong Showcase của TikTok Studio — xem mục 5.3).
- Nếu **dạng giá che trong video/caption không còn đúng** với giá live thì **bỏ dòng giá đó** (không sửa thành giá khác, chỉ bỏ đi).
- **Ví dụ:** video nói "chỉ 1xx cá" nhưng giá live đã lên 250.000₫ (dạng che đúng phải là "2xx cá") → bỏ dòng giá, không sửa thành "2xx cá" trong caption đã quay (vì voice trong video vẫn nói "1xx cá", sửa caption sẽ lệch với voice).

### 8.4. Mọi claim khác phải đúng từng chữ trên trang sản phẩm
- Mọi claim khác (tính năng, độ phủ, cách dùng, rating, số lượng đã bán) phải **xuất hiện đúng từng chữ trên trang sản phẩm (PDP)**.
- Không bịa tính năng, không phóng đại số liệu.
- **Phương pháp xác minh claim PDP 3 tầng** (xem chi tiết ở skill Quy trình đăng bài §6.4; tóm tắt): **(a)** lúc CHỌN sản phẩm mới đọc PDP — nguồn chính là app TikTok (PDP web hay bị chặn), ghi tính năng đúng từng chữ vào hồ sơ sản phẩm (bảng chốt) kèm nguồn + thời điểm; **(b)** lúc VIẾT kịch bản chỉ dùng tính năng trong hồ sơ đã lưu — không mở lại PDP, không thêm tính năng mới; **(c)** lúc ĐĂNG chỉ kiểm tra lại giá live + tồn kho qua TikTok Studio product picker — chỉ xác minh giá/tồn, không xác minh claim. Nếu PDP không mở được ở đâu và không có hồ sơ PDP đã lưu thì tính năng là **CHƯA XÁC MINH** → sản phẩm **CHỜ XÁC MINH**, không chốt, không viết claim, nhờ khách kiểm tra trong app (ghi rõ Product ID + cần kiểm tra gì).

---

## 9. Nhạc nền — remix Việt/Trung hot trend, không lời, âm lượng vừa

### 9.1. Quy tắc nhạc v5 (thay thế hoàn toàn quy tắc nhạc cũ)
| Quy tắc | Nội dung |
|---|---|
| **Thể loại** | **Nhạc REMIX VIỆT hoặc REMIX TRUNG đang HOT TREND**, PHÙ HỢP với nội dung / mood của video đó. |
| **Cấm phonk** | **KHÔNG dùng nhạc phonk nữa** (đăng phonk nhiều nghe không hay). |
| **Cấm chill** | **KHÔNG dùng nhạc chill.** |
| **Cấm bài Rubik** | **KHÔNG dùng bài "Montagem da Chupeta - Lthiago"** (bài Rubik). |
| **Không trùng bài** | **KHÔNG dùng cùng một bài cho nhiều video trong cùng ngày.** Mỗi video một bài khác nhau. |
| **Bản quyền** | Chỉ dùng nhạc **có giấy phép thương mại** trong **thư viện nhạc TikTok Studio**. |
| **Ví dụ chuẩn** | **"âm thanh gốc - Air Remix"** — bài đã dùng cho video 8h30 và được khách duyệt, đúng kiểu cần dùng. |

### 9.2. Quy tắc nhạc không lời (ưu tiên)
- **Ưu tiên nhạc KHÔNG LỜI** (instrumental / KO VOCAL).
- Nếu bài có lời thì **chọn ĐOẠN KHÔNG LỜI** của bài đó — đoạn có lời dễ lẫn vào giọng đọc của video.
- **Lý do:** đoạn có lời hay bị lẫn vào tiếng voice của video, làm người xem khó nghe rõ giọng đọc.

### 9.3. Âm lượng nhạc v2 — to hơn trước, cân chỉnh theo từng bài
- **Điểm bắt đầu: khoảng −10dB (~25–30%).** (Mức cũ −20dB / ~5–10% là quá nhỏ, nhạc nghe không rõ.)
- **CÂN CHỈNH THEO TỪNG BÀI:** mỗi bài nhạc có âm lượng gốc khác nhau, nên phải nghe thử và chỉnh sao cho **nhạc nghe rõ, không quá nhỏ, nhưng giọng đọc vẫn rõ và nổi trên nhạc**. Không để nhạc át giọng đọc.
- **Không dùng một mức âm lượng cố định cho mọi bài.**

### 9.4. Danh sách nhạc gợi ý (tham khảo — phải tìm trong thư viện TikTok Studio)
**Nhạc remix Việt hot trend:** Thành Đô remix, Thanh Xuân Không Đợi remix, Thương Nhau Đến Thế remix, Sóng Gió remix, Nụ Cười Của Em remix, Anh Vội Quên, Lo Người Ướt Áo, Ngày Mình Chia Tay, Em Thua Cô Ta, Tránh Duyên, Cô Thắm Không Về, Sao Băng, các bản mashup remix Việt hot trend.
**Nhạc remix Trung / Douyin hot trend:** 绿野仙踪 (Lục Dã Tiên Tung) — sáo trúc instrumental, hợp video nhà cửa / ấm cúng; 弥渡山歌 (Di Độ Sơn Ca) — electronic folk remix, sôi động, hợp Gen Z; 热爱105°C的你 (Super Idol) — vui nhộn, hợp Gen Z; 如果我一颗心被你俘虏 — #1 Douyin; 大展鸿图 — Cantonese opera rap.
**Video Giáng sinh / Noel:** dùng nhạc Giáng sinh remix (ví dụ: "Sleigh Ride (Trap Remix)", "We Wish You a Merry Christmas (music box)").
**Lưu ý:** danh sách trên là gợi ý. Bài nhạc **phải có trong thư viện TikTok Studio** mới dùng được. Video YouTube / compilation không chứng minh bài đó có trong thư viện TikTok.

### 9.5. Ví dụ nhạc đã dùng thật (đúng quy tắc)
| Video | Bài nhạc đã dùng | Ghi chú |
|---|---|---|
| 8h30 (hộp vải) | "âm thanh gốc - Air Remix" | **Ví dụ chuẩn, khách đã duyệt** |
| 11h30 (đèn LED) | "Sleigh Ride (Trap Remix)" | Nhạc Giáng sinh remix |
| 15h30 (màng bọc) | "绿野仙踪" – 陈悦 | Không lời |
| 18h30 (màng bọc, Event Tết) | "Thành Đô (remix)" | Remix Việt hot trend (theo danh sách nhạc hot trend 07/12) |
| 20h30 (cốc Noel) | "Thanh Xuân Không Đợi (remix)" | Remix Việt, beat |

**Lưu ý:** bảng trên ghi tên bài theo danh sách nhạc hot trend 07/12 (không ghi số phiên bản cụ thể kiểu "Remix 9" hay "Beat" — các hậu tố phiên bản đó không kiểm chứng được). Khi đăng, tìm tên bài trong thư viện nhạc TikTok Studio; bài nào không có thì chọn bài remix Việt/Trung khác đang trend trong thư viện, hợp mood video.
| 22h30 (cốc Noel, Event) | "We Wish You a Merry Christmas (music box)" | Không lời, Giáng sinh |

### 9.6. Cách chọn nhạc cho một video
1. Xem **nội dung / góc / mood** của video (vui, ấm cúng, Giáng sinh, Gen Z, dọn nhà, ...).
2. Chọn **1 bài** trong danh sách gợi ý (mục 9.4) hoặc bài remix Việt/Trung khác đang trend trong thư viện, **hợp mood video**.
3. **Ưu tiên bản không lời** hoặc đoạn không lời của bài đó.
4. Kiểm tra bài đó **chưa dùng cho video nào khác trong ngày** (không trùng bài).
5. Đặt âm lượng bắt đầu **~−10dB**, nghe thử, **cân chỉnh theo bài** sao cho nhạc rõ mà giọng đọc vẫn nổi.

---

## 10. Gắn giỏ hàng — đúng Product ID, đúng vị trí

### 10.1. Quy tắc gắn giỏ hàng
- Gắn **đúng sản phẩm của video đó** — đúng **Product ID** (không nhầm với sản phẩm khác cùng shop, không nhầm SKU).
- Giỏ hàng hiển thị ở **góc trái dưới** của video.
- **Kiểm tra lại** trong bản xem trước của Studio: chip giỏ hàng hiển thị đúng tên sản phẩm + giá (giá hiển thị trong chip là giá live, không phải giá che — đó là giá hệ thống tự hiện, không vi phạm quy tắc giá che).

### 10.2. Lưu ý về Showcase (nhắc lại — quan trọng)
- TikTok Studio trên web **KHÔNG thêm được sản phẩm MỚI vào Showcase**.
- Nếu sản phẩm chưa có trong Showcase: **dừng lại, không đăng**. Báo khách thêm sản phẩm vào Showcase bằng **app TikTok trên điện thoại**, rồi đăng sau.
- Sản phẩm phải **Active** trong Showcase (không hết hàng, không bị gỡ).

---

## 11. Đăng trên TikTok Studio — từng bước

### 11.1. Trình duyệt và đăng nhập
- Dùng **trình duyệt cloud** (web máy tính) để đăng trên TikTok Studio. Ưu tiên trình duyệt cloud 1.
- **Đăng nhập TikTok do khách tự làm** qua trình duyệt (takeover). Agent tự đăng nhập có thể kích hoạt xác minh / khóa tài khoản.
- **Không dùng trình duyệt trên điện thoại** cho TikTok Studio (chưa đăng nhập TikTok, gặp CAPTCHA, không đăng được).

### 11.2. Upload video — lưu ý về file grant (QUAN TRỌNG)
- **Một browser task CHỈ upload được file đã được cấp rõ ràng qua tham số `files`.**
- File mà task tự tải về (ví dụ tải từ Drive) sẽ **bị từ chối** khi upload lại lên TikTok Studio.
- **Vì vậy:** trước khi đăng, phải có **bản sao local** của file `final.mp4` (đã kiểm tra đúng kích thước + SHA256) và **cấp file đó qua tham số `files`** cho browser task.
- **Kiểm tra file trước khi upload:** đúng file của khung giờ đó, đúng kích thước byte, đúng SHA256 (so với phiếu QC).

### 11.3. Điền caption + hashtag
1. Dán **caption** đã viết (mục 6) vào ô mô tả.
2. Dán **5 hashtag** đã chọn (mục 7) vào cuối caption.
3. Kiểm tra lại bằng script `scripts/check-caption.py` (skill Quy trình đăng bài) **trước khi bấm đăng**.

### 11.4. Chọn nhạc nền
1. Mở **thư viện nhạc** trong TikTok Studio.
2. Tìm bài nhạc đã chọn (mục 9) — **phải có trong thư viện** mới dùng được.
3. **Ưu tiên bản không lời** hoặc đoạn không lời của bài đó.
4. Đặt âm lượng bắt đầu **~−10dB (~25–30%)**, nghe thử, **cân chỉnh theo bài** sao cho nhạc rõ mà giọng đọc vẫn nổi.
5. **Không dùng** nhạc phonk, nhạc chill, bài Rubik, bài đã dùng cho video khác trong ngày.

### 11.5. Gắn giỏ hàng
1. Mở **trình chọn sản phẩm** trong luồng Upload (chỉ hiện **sau khi đã chọn file video**).
2. Tìm sản phẩm trong Showcase, chọn **đúng Product ID** của video đó.
3. Kiểm tra **chip giỏ hàng** hiển thị trong bản xem trước: đúng tên sản phẩm, đúng vị trí góc trái dưới.
4. Kiểm tra **giá live** hiển thị trong trình chọn sản phẩm (để kiểm chứng nội bộ — xem mục 5.3 và 8.3).

### 11.6. Cài đặt và bấm đăng
| Cài đặt | Giá trị | Ghi chú |
|---|---|---|
| **Nội dung do AI tạo** (AI-generated content) | **KHÔNG tích** | Không bao giờ tích ô này. TikTok có thể **tự gắn nhãn** "Có chứa nội dung do AI tạo" — đó là TikTok tự gắn, không phải do mình tích. |
| **Khai báo nội dung quảng bá** (Branded content / Paid partnership) | **BẬT** — "Nội dung định hướng thương hiệu" | Bắt buộc bật cho video affiliate. |
| **Cho phép tải lên chất lượng cao** (High-quality upload) | **BẬT** | Bật để video giữ chất lượng gốc. |
| **Đối tượng xem** (Who can watch) | **Everyone** (Mọi người) | Không giới hạn đối tượng. |
| **Hẹn giờ đăng** (Schedule) | **KHÔNG dùng** | Đăng trực tiếp, ngay lúc đó. Không hẹn giờ trong Studio. |

5. Bấm **Đăng trực tiếp, ngay lúc đó**.

### 11.7. Xử lý sự cố khi upload
- Nếu upload lần đầu báo lỗi **"Something went wrong"**: **tải lại trang (Retry)** và upload lại. Không vội báo lỗi cho khách ngay sau 1 lần lỗi.
- Nếu upload lỗi nhiều lần: kiểm tra lại file (kích thước, SHA256, định dạng), kiểm tra kết nối, rồi thử lại.
- Nếu vẫn không đăng được sau khi đã thử các cách trên: **báo khách**, ghi rõ khung giờ và lỗi gì, không đăng file chưa kiểm chứng.

---

## 12. Sau khi đăng — xác minh và lưu hồ sơ

### 12.1. Xác minh bài đăng tồn tại (bắt buộc, làm ngay sau khi đăng)
- **Đọc lại bài đăng** để xác minh bài thực sự tồn tại (mở link video, kiểm tra tác giả, mô tả, nhạc, thời lượng).
- **Mở link video trực tiếp trong tab mới đôi khi trả về HTTP 403.** Cách làm: vào **trang cá nhân của kênh** rồi điều hướng nội bộ đến video đó.
- Công cụ đọc văn bản trang web **có thể đọc được** trang video công khai để xác minh bài đăng tồn tại (tác giả, mô tả, nhạc, thời lượng, số lượt xem).
- **Không gửi thông báo** nếu chưa xác minh được link bài đăng.
- **Không gửi thông báo** nếu video mới chỉ được lên lịch (đã hẹn giờ) mà chưa đăng thật.

### 12.2. Kiểm tra lại bằng app (khuyến nghị)
- **Web player** của TikTok đôi khi hiển thị **trắng / đen / 00:00** trong khi video vẫn phát bình thường trên app. Đây là giới hạn của web player, không phải lỗi video.
- Khi có thể, **kiểm tra lại bằng app TikTok trên điện thoại**: video phát được không, giỏ hàng hiển thị không, nhạc có tiếng không.
- Nếu app phát bình thường thì video **không có vấn đề**, dù web player hiển thị trắng/đen.

### 12.3. Lưu hồ sơ đăng (sau mỗi video đã đăng)
Ghi vào file theo dõi / báo cáo ngày:
- Slot (khung giờ kế hoạch) + ngày đăng
- Tên sản phẩm + Product ID + SKU hero
- Link video đầy đủ (dạng `https://www.tiktok.com/@[tên_kênh]/video/[video_id]`)
- Giờ đăng thực tế (so với giờ kế hoạch — đăng muộn vẫn ghi giờ kế hoạch trong thông báo)
- Caption + 5 hashtag + nhạc đã dùng (để không trùng bài, không trùng hashtag)
- Trạng thái QC (ĐẠT, fix mấy lượt) + SHA256 final đã đăng
- Link final trên Drive + phiếu QC

### 12.4. Hiệu suất sau đăng (cập nhật khi có dữ liệu, không chặn báo cáo sản xuất)
| Video ID/slot | Tuổi video/cửa sổ | View | Click giỏ | Đơn hợp lệ | GMV | HH ước tính | HH thực nhận | HH thực nhận/1000 view |
|---|---|---|---|---|---|---|---|---|

Ghi nguồn, thời điểm lấy, đơn hủy/hoàn, trạng thái quyết toán, tỷ lệ giữ chân nếu có. CTR = click/view; CVR = đơn hợp lệ/click (chỉ khi cùng phạm vi); HH/1000 view = HH thực nhận/view*1000. Mẫu số 0 hoặc thiếu dữ liệu ghi N/A/chưa xác minh; không dùng hoa hồng niêm yết thay thực nhận. **Báo cáo tổng hợp lưu trong folder ngày; phiếu QC từng video lưu trong folder slot** (xem mục 3.6) — không gộp hai loại vào cùng một chỗ. Cập nhật hiệu suất theo video ID không ghi đè dữ liệu gốc.

---

## 13. Thông báo — đúng một dòng

### 13.1. Mẫu thông báo (sau mỗi video đã đăng và đã xác minh link)
Sau khi **mỗi video đã đăng và đã xác minh link bài đăng tồn tại**, nhắn **ĐÚNG MỘT DÒNG** theo mẫu:

> Mình đã đăng video khung giờ [X], sản phẩm là [Y] — [Link video].

- **[X]** = khung giờ **kế hoạch** (ví dụ "20h30", "22h30") — ghi khung giờ kế hoạch **kể cả khi đăng muộn**.
- **[Y]** = tên sản phẩm (ngắn gọn).
- **[Link video]** = link đầy đủ của bài đăng (dạng `https://www.tiktok.com/@[tên_kênh]/video/[video_id]`).
- **Không gửi thêm** báo cáo quá trình, thông số, kịch bản, footage, credit hay kết quả QC trong chat. Dữ liệu chi tiết đã lưu theo Final-QC. Báo cáo chi tiết chỉ khi được hỏi hoặc khi có sự cố quan trọng.
- **Script `scripts/make-notify.py`** tạo đúng dòng thông báo này từ slot + sản phẩm + link (xem mục 15) — dùng script để không sai mẫu.

### 13.2. Khi nào KHÔNG thông báo
- **Chưa xác minh được link bài đăng** → không thông báo.
- **Video mới chỉ được lên lịch** (đã hẹn giờ) mà chưa đăng thật → không thông báo.
- **Video lỗi / không đăng được** → không thông báo theo mẫu đăng thành công (xem mục 13.4 — thông báo lỗi riêng).
- **Quy tắc ban đêm (mục 13.3)** → không thông báo nếu không có lỗi.

### 13.3. Quy tắc ban đêm (0h–5h)
- **Từ 0h đến 5h sáng:** nếu **không có lỗi** thì **không nhắn** thông báo.
- Chỉ nhắn khi **có lỗi** (video lỗi, không đăng được, vi phạm, ...).
- Các video đăng thành công trong khung 0h–5h sẽ được **tổng hợp báo cáo vào buổi sáng** (nếu khách yêu cầu).
- **Script `scripts/make-notify.py --time HH:MM`** tự kiểm tra quy tắc ban đêm: 0h–5h + không lỗi → báo "IM LẶNG" (không gửi thông báo); có lỗi → báo "NHẮN LỖI".

### 13.4. Thông báo lỗi (khi video không đăng được / hết lượt fix)
- **Báo lỗi ngay** (kể cả ban đêm — quy tắc ban đêm chỉ im lặng khi KHÔNG có lỗi).
- Nội dung báo lỗi (ngắn gọn, đủ thông tin):
  - Video nào (slot + ngày + sản phẩm)
  - Lỗi gì (không đăng được vì sao / hết 2 lượt fix / vi phạm gì)
  - Đã làm gì (đã thử fix mấy lần, đã thử lại upload mấy lần)
  - Cần khách làm gì (thêm sản phẩm vào Showcase / quyết định đăng hay bỏ / ...)
- **Không báo lỗi chung chung** ("video lỗi", "không đăng được") — phải ghi rõ lỗi gì, video nào.
- **Báo video không fix được sau 2 lượt** — ghi rõ đã fix 2 lượt, lỗi còn lại, không đăng.

### 13.5. Báo cáo tổng hợp (khi khách yêu cầu / buổi sáng sau đêm sản xuất)
- Tổng hợp đủ 10 slot: đã đăng mấy, đang QC mấy, đang fix mấy, blocked mấy, báo lỗi mấy, chưa có final mấy.
- Bảng: Slot | Loại | Sản phẩm/ID | Giá | Hoa hồng %/đơn | QC/trạng thái | Duration | Link final/phiếu.
- Tổng kết: đạt lần đầu / số final đã QC lần đầu; tổng credit xác minh; thời gian sản xuất và số fix; lỗi lặp và một đề xuất cải tiến.
- **Không cộng credit trùng hoặc tính thời gian song song thành thời gian thực trôi qua.**

---

## 14. Lỗi thường gặp + cách xử lý

### 14.1. Lỗi lưu final / QC
| Lỗi | Dấu hiệu | Xử lý |
|---|---|---|
| **Final tải về không có trên máy / 0 byte** | Trình duyệt báo đã tải nhưng file không có | Mở preview trong tab mới rồi bấm "Tải xuống" (skill Làm Drive mục 6); kiểm tra lại SHA256 |
| **SHA256 không khớp sau khi tải** | SHA256 file local khác SHA256 trong manifest / phiếu QC | File tải lỗi — tải lại; không dùng file lỗi |
| **ffprobe báo sai thông số** | Sai độ phân giải / FPS / codec / bitrate / thời lượng | Gửi Antigravity fix (tính vào 2 lượt fix) — render lại đúng chuẩn |
| **Text thiếu Stroke hoặc Shadow** | Chữ không có Stroke đen hoặc không có Shadow đen | QC FAIL — gửi Antigravity fix (1 lượt); kiểm tra lại toàn bộ chữ trên bản mới |
| **LUT sai cường độ / áp 2 lần** | Màu sai, da bị ám màu, sản phẩm đổi màu | QC FAIL — gửi Antigravity fix (áp LUT đúng 35%, 1 lần, trước text) |
| **Audio có nhạc / SFX / hai giọng chồng** | Nghe thấy nhạc nền, sound effect, hoặc 2 giọng cùng lúc | QC FAIL — gửi Antigravity fix (mute tất cả audio nguồn, chỉ track Voice Studio) |
| **A/V không đồng bộ** | Câu thoại không khớp hình ảnh tại đúng giây | QC FAIL — gửi Antigravity fix (chỉnh timeline theo voice thực tế, dùng B-roll nếu lệch khẩu hình) |
| **Sai SKU / sai nhân vật** | Sản phẩm trong final sai mẫu/màu; mặt nhân vật khác ảnh neo | QC FAIL — gửi Antigravity fix (kiểm tra lại source, đúng SKU/nhân vật) |
| **Hết 2 lượt fix vẫn lỗi** | Đã fix 2 lần, final vẫn lỗi | BÁO LỖI, giữ file/log, không đăng (mục 4.3); thông báo lỗi cho khách (mục 13.4) |

### 14.2. Lỗi đăng bài / vi phạm
| Lỗi | Dấu hiệu | Xử lý |
|---|---|---|
| **Sản phẩm chưa có trong Showcase** | Trình chọn sản phẩm không tìm thấy sản phẩm | Dừng lại, không đăng. Báo khách thêm sản phẩm vào Showcase bằng app TikTok, rồi đăng sau. |
| **Sản phẩm hết hàng / bị gỡ** | Showcase báo sản phẩm không Active | Không đăng. Báo khách; chọn sản phẩm khác hoặc chờ hàng về. |
| **Upload bị từ chối (file không được cấp)** | Studio báo file không được cấp cho task | Cấp file local qua `files` rồi upload lại (mục 11.2) — không upload file trình duyệt tự tải |
| **Upload báo "Something went wrong"** | Lỗi upload lần đầu | Tải lại trang (Retry) và upload lại. Không vội báo lỗi cho khách ngay sau 1 lần lỗi. |
| **Video bị TikTok xóa sau khi đăng** | Video biến mất, có thông báo vi phạm | Không đăng lại video đó. Kiểm tra lý do vi phạm (vật nguy hiểm / hàng giả / giá gây hiểu lầm / ...), ghi vào phiếu QC, báo khách. |
| **Video LocknLock 21h ngày 05/12 bị TikTok xóa vì vật nguy hiểm** | Video đã bị xóa, không khôi phục được | **Không đăng lại video này dưới bất kỳ hình thức nào** (không đăng lại bản cũ, không làm lại cùng góc có vật nguy hiểm). Ghi vào phiếu QC, báo khách. |
| **Giá live đổi sau khi quay** | Dạng giá che trong video không còn đúng với giá live | Bỏ dòng giá trong caption (mục 8.3) — không sửa thành giá khác (voice vẫn nói dạng cũ, sửa caption sẽ lệch voice). |
| **Video đăng trùng / repost** | Phát hiện video đã đăng rồi | Không đăng lại. Kiểm tra hồ sơ đăng (mục 12.3) để biết video nào đã đăng. |

### 14.3. Quy tắc an toàn và chống vi phạm (áp dụng khi đăng)
- **An toàn tài khoản trên hết** — trên hoa hồng, doanh thu, view, số lượng.
- On-screen product = đúng sản phẩm đã gắn link; chỉ claim đúng PDP từng chữ; không tuyệt đối ("cực kỳ", "số 1", "100%", "tốt nhất", "cam kết"); không hàng nhái; không vật nguy hiểm (dao/lưỡi/vật sắc/vũ khí/lửa, đặc biệt cận cảnh).
- Không mặt/giọng người thật/trẻ em trừ khi đã xác minh và được phép.
- Nếu không xác minh được tính tuân thủ thì **KHÔNG ĐĂNG — báo khách**.
- Sản phẩm đã bị phạt vì hàng giả thì **không bao giờ dùng lại** nếu chưa có phê duyệt của khách + bằng chứng rủi ro. **Tên cấm cụ thể: tai nghe A10 PRO — Product ID `1731387361587463422` — đã bị phạt hàng giả** (video bị gắn cờ vi phạm hàng giả, mất điểm CHR, kháng cáo bị từ chối). **Tuyệt đối không dùng lại A10 PRO** nếu chưa có phê duyệt của khách + bằng chứng giải quyết rủi ro. Đối chiếu Product ID từng ký tự trước khi chốt bất kỳ sản phẩm nào.

---

## 15. Script kèm theo

### 15.1. `scripts/check-final-package.py` — Kiểm tra gói final trước khi đăng
- **Dùng để:** kiểm tra folder slot trên máy local (hoặc folder đã tải về) có đủ gói final để đăng không, trước khi mở TikTok Studio.
- **Kiểm tra:** final có không — lấy **version CAO NHẤT** (`final_vNN.mp4` có số NN lớn nhất; `final.mp4` tính là bản đầu) chứ không chỉ v02/v01; thông số kỹ thuật đúng chuẩn xuất không (ffprobe: H.264, 1080x1920, 30fps CFR, yuv420p, **BT.709/SDR**, **bitrate video ~15 Mbps**, **faststart (moov trước mdat)**, AAC-LC 44.1kHz stereo, 30–45s); `phieu-qc.md` có không và có ghi đúng cụm trạng thái **`ĐẠT — SẴN SÀNG ĐĂNG`** không (script loại trừ `CHƯA ĐẠT` / `KHÔNG ĐẠT` trước — chỉ thấy chữ "ĐẠT" rời thì chưa đủ); file SRT (`final.srt`) có không; bảng đồng bộ (`bang-dong-bo.md`) có không; kịch bản (script.md + script-tagged.md) có không; SHA256 của final có ghi trong phiếu QC không (và có khớp file thật không).
- **Cách dùng:** `python3 check-final-package.py /duong/dan/folder-slot/ [--qc phieu-qc.md]`
- **Kết quả:** PASS / FAIL + liệt kê từng lỗi (thiếu file nào, thông số nào sai, QC chưa ĐẠT). FAIL thì không đăng — sửa/xác minh lại trước.
- **Khác với script khác:** `check-drive-folder.py` (skill Làm Drive) kiểm tra tài sản TRƯỚC Antigravity (kịch bản, clip Flow, trám); `verify-final.py` (skill Làm Antigravity) kiểm tra THÔNG SỐ KỸ THUẬT của final; script này kiểm tra GÓI ĐĂNG (final + QC ĐẠT + SRT `final.srt` + bảng đồng bộ `bang-dong-bo.md` + kịch bản + SHA256) — đủ 3 script mới đủ điều kiện đăng.

### 15.2. `scripts/make-notify.py` — Tạo dòng thông báo đúng mẫu + kiểm tra quy tắc ban đêm
- **Dùng để:** tạo đúng 1 dòng thông báo sau khi đăng (mục 13.1) và kiểm tra có nên nhắn ngay không (quy tắc ban đêm 0h–5h).
- **Cách dùng:**
  - Thông báo đăng thành công: `python3 make-notify.py --slot 20h30 --product "Cốc sứ Noel" --link "https://www.tiktok.com/@kenh/video/1234567890" [--time 20:45]`
  - Thông báo lỗi: `python3 make-notify.py --slot 0h30 --product "Son tint" --error "sản phẩm chưa có trong Showcase" [--time 00:27]`
- **Kết quả:** in ra dòng thông báo đúng mẫu + trạng thái (NHẮN NGAY / IM LẶNG theo quy tắc ban đêm / NHẮN LỖI).
- **Kiểm tra:** link phải đúng định dạng `https://www.tiktok.com/@[tên_kênh]/video/[video_id]` (sai định dạng thì báo lỗi, không tạo thông báo); slot phải đúng định dạng giờ (`0h30`, `20h30`, `13h`, ...) — **định dạng đúng là `13h`, không phải `13h00`** (script từ chối `13h00`); 0h–5h + không lỗi → IM LẶNG (không nhắn); có lỗi → NHẮN LỖI (kể cả ban đêm).

### 15.3. Quy tắc dùng script
- Script là **công cụ hỗ trợ kiểm tra và tạo thông báo**, không thay thế kiểm tra bằng mắt (xem/nghe final, kiểm tra chữ, LUT, đồng bộ A/V, kiểm tra giỏ hàng trong Studio phải làm bằng mắt).
- Chạy `check-final-package.py` cho **mọi video** trước khi đăng — không đăng video chưa kiểm tra gói final.
- Chạy `make-notify.py` để tạo dòng thông báo — không gõ thông báo bằng tay (dễ sai mẫu: sai giờ, sai tên sản phẩm, link thiếu).
- Nếu script báo PASS nhưng kiểm tra bằng mắt phát hiện lỗi (ví dụ: sai SKU, sai mặt, giỏ hàng sai sản phẩm) thì **kiểm tra bằng mắt thắng** — không đăng.

---

## 16. Cần lấy từ khách hàng lúc setup (không có sẵn trong skill)

Skill này không chứa thông tin tài khoản. Khi setup cho khách hàng mới, lấy các thông tin sau từ khách hàng (chỉ lấy, không ghi sẵn giá trị thật vào skill):

| Thông tin cần lấy | Dùng để làm gì |
|---|---|
| Kênh TikTok (tên kênh) | Đăng video, gắn giỏ hàng, kiểm tra Showcase |
| Tài khoản Google có gói Ultra | Làm Flow, Antigravity, Gemini, Drive (Antigravity và Drive dùng cùng 1 tài khoản) |
| Voice clone của kênh (ID và tên voice trong Voice Studio) | Voice Studio đọc giọng cho mọi video |
| Bộ ảnh nhân vật cố định của kênh | Nhân vật xuất hiện trong mọi video (Character Lock) |
| Folder chính trên Drive (tên folder) | Chứa toàn bộ folder ngày và folder slot |
| Quy tắc riêng của khách hàng (nếu có) | Ví dụ: caption dài hơn 3 dòng, hashtag khác 5, nhạc khác quy tắc v5 — ghi đè lên quy tắc mặc định trong skill và ghi rõ đã ghi đè |

**Bảo mật:** không ghi mật khẩu, mã xác minh, hay thông tin đăng nhập vào skill hay bất kỳ file nào của bộ skill. Thông tin đăng nhập chỉ dùng lúc setup qua kênh bảo mật riêng, không lưu trong skill.

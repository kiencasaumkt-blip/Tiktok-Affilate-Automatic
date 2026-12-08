# WORKFLOW CHI TIẾT — Kênh TikTok Shop [Tên tài khoản TikTok — lấy từ khách ở bước setup]

*Bản đã khử thông tin tài khoản (08/12/2026), làm từ workflow gốc 07/12/2026 19:21. Mọi giá trị tài khoản thật đã được thay bằng placeholder dạng [.... — lấy từ khách ở bước setup]. Các quy tắc đã sửa theo quyết định mới nhất xem mục F.*

## A. LỊCH ĐĂNG & SẢN XUẤT

**10 video/ngày, khung giờ cố định (Asia/Ho_Chi_Minh):**
- Tối ưu hoa hồng: 0h30, 2h30, 6h30, 13h, 15h30, 20h30
- Event: 8h30, 11h30, 18h30, 22h30

**Sản xuất:**
- Bắt đầu tự động 23h00 hôm trước, làm đủ 10 video của ngày hôm sau theo thứ tự slot, 0h30 làm trước.
- 0h30 + 2h30 là sản phẩm Gen Z (không nhất thiết Home & Living). 8 slot còn lại là Home & Living.
- Làm xong slot nào trước thì đăng slot đó, nếu muộn thì đăng muộn sau khi QC đạt — không hạ chất lượng để kịp giờ.
- Mỗi video phải có hook/góc/demo thật sự khác nhau, không đăng lại video cũ.

## B. QUY TRÌNH SẢN XUẤT (làm video)

**1. Chọn sản phẩm (xem mục D).**

**2. Viết kịch bản bằng Gemini** ([Tài khoản Google Ultra dùng cho Gemini — lấy từ khách ở bước setup], model Hydrogen High — xác minh lại tên model tại thời điểm chạy). Prompt v3: dùng skill @humanizer viết kịch bản ~40 giây theo AIDA, ngôn ngữ tự nhiên, đánh trúng nỗi đau khách hàng, hook thật mạnh (hành động bất ngờ, giật gân, la hét). Không viết giá số vào kịch bản. Sau đó prompt #2: thêm lệnh cảm xúc của Voice Studio vào kịch bản.

**3. Google Flow làm clip:** Flow tạo 100% clip theo kịch bản (không thoại, không lip-sync, chỉ âm thanh sản phẩm/hành động/môi trường). Đồng thời tìm thêm nhiều cảnh trám (filler) trên mạng — sản phẩm hiện rõ, ít người. Flow + cảnh trám đều gửi sang Antigravity. Không có ngưỡng tỉ lệ trám/clip kịch bản (không ratio gate) — chỉ ghi lại tỉ lệ T/R/A thực tế của từng video.

**4. Antigravity dựng video:** Mỗi video một conversation Antigravity riêng, không dùng chung. Trong mỗi conversation mới: cài Voice Studio TRƯỚC, kiểm tra health OK (localhost:3900/health status "ok" + /setup/status models_ready true), rồi mới dựng. Voice clone dùng chung: [Voice clone ID — lấy từ khách ở bước setup] ([Tên voice clone — lấy từ khách ở bước setup]). Antigravity dùng Skill Editfortiktok + Remotion + Voice Studio để đọc lại toàn bộ giọng từ kịch bản đã gắn tag cảm xúc, tắt hoàn toàn âm gốc của Flow và footage thật. Text căn giữa, Stroke đen + Shadow đen, LUT Action 5 cường độ 35%. Thêm đầy đủ chuyển cảnh, sound effect, cảnh trám. Tự kiểm tra sau khi render, sửa lỗi trước khi bàn giao final.mp4. Chuẩn âm thanh giọng đọc: normalize −16 LUFS, true peak ≤ −1 dBTP. Thông số export final: H.264 1080x1920 30fps, 15 Mbps, AAC 44.1kHz 192–200 kbps, thời lượng 30–45s.

**5. Final-QC v4.1:** Kiểm tra 6 cổng (hình ảnh, âm thanh, text, đồng bộ giọng-hình, tỉ lệ, Drive). Tối đa 2 lần fix cho mỗi video. Đạt thì mới được đăng.

## C. QUY TRÌNH ĐĂNG BÀI (TikTok Studio, trình duyệt cloud)

**Trước khi đăng:**
- Kiểm tra đúng video của khung giờ đó, đã ĐẠT QC, chưa đăng trùng.
- Kiểm tra lại giá live của sản phẩm trong Showcase Studio (không viết giá chính xác vào caption).
- Gắn giỏ hàng đúng sản phẩm (ID đúng) ở góc trái dưới.
- Nếu sản phẩm chưa có trong Showcase thì KHÔNG đăng được — bạn phải thêm sản phẩm vào Showcase bằng app TikTok trước.

**Caption (quy tắc mới 07/12 13:07):**
- Chỉ 2–3 dòng, ngắn gọn, giật gân, hài hước. Không dài dòng.
- Dòng giá (nếu có) tính trong 2–3 dòng này.

**Hashtag (quy tắc mới 07/12 13:08):**
- ĐÚNG 5 hashtag. 5 là tối đa TikTok có tác dụng, thêm nữa cũng vô ích.
- Hashtag RỘNG, bao quát theo chủ đề đời sống (VD hộp vải: #doisong #dondep #nhacua #sapxep #meovat), không hashtag đúng tên sản phẩm.
- KHÔNG dùng #TikTokShop, #TikTokShop1212, #SaleToChotNam hay hashtag sale/linh tinh.

**Nhạc nền (quy tắc mới 07/12):**
- Không phonk, không chill, không bài Rubik "Montagem da Chupeta - Lthiago".
- Nhạc remix Việt hoặc remix Trung đang HOT TREND, hợp nội dung/mood từng video. Không dùng trùng một bài nhạc trong cùng một ngày (quy tắc không trùng chỉ áp dụng trong cùng ngày, sang ngày khác được dùng lại).
- Ưu tiên nhạc KHÔNG LỜI (instrumental/KO VOCAL); nếu bài có lời thì chọn đoạn không lời của bài đó (đoạn có lời dễ lẫn vào giọng đọc).
- Âm lượng: khoảng −10dB (~25–30%) làm điểm bắt đầu, và cân chỉnh theo từng bài (mỗi bài có âm lượng gốc khác nhau) sao cho nhạc nghe rõ mà giọng đọc vẫn nổi. Mức −10dB này là KHUYẾN NGHỊ, không phải ngưỡng FAIL cứng.
- Ví dụ chuẩn bạn đã duyệt: 'âm thanh gốc - Air Remix'.
- Chỉ dùng nhạc có bản quyền trong thư viện TikTok Studio.

**Giá che (quy tắc v4):**
- Giá 70.000–99.000₫: chỉ nói "vài chục nghìn" / "mấy chục nghìn", không con số.
- Giá khác: chữ số đầu + "x"/"xx" (178.000₫ → "chỉ 1xx cá"; 56.000₫ → "5x cá"; 234.000₫ → "chỉ 2xx cá").
- Không bao giờ viết giá chính xác, không "chỉ còn hơn/chỉ hơn/còn hơn + số", không "chưa đến XXX cá" với XXX cụ thể.
- Nếu giá live đổi khiến dạng che không còn đúng thì bỏ dòng giá.

**Cài đặt khi đăng:**
- Không tích ô nội dung do AI tạo (TikTok có thể tự gắn nhãn).
- Bật khai báo nội dung quảng bá "Nội dung định hướng thương hiệu".
- Cho phép tải lên chất lượng cao.
- Đăng trực tiếp, không hẹn giờ.

**Sau khi đăng:**
- Đọc lại bài đăng để xác minh bài thực sự tồn tại, rồi nhắn đúng một dòng: "Mình đã đăng video khung giờ [X], sản phẩm là [Y] — [Link video]."
- Từ 0h–5h: nếu không có lỗi thì không nhắn, chỉ nhắn khi có lỗi.

## D. CHỌN SẢN PHẨM

**Bộ lọc cứng (bắt buộc, không hạ chuẩn):**
- Điểm sản phẩm ≥4.5 (nếu có hiển thị), nếu không thì rating ≥4.5 sao.
- Shop ≥4.7 sao trong mọi trường hợp.
- Hoa hồng ≥5%.
- Nếu không có sản phẩm đạt chuẩn thì báo slot trống / CHỜ XÁC MINH, không chọn sản phẩm cao nhất làm thay thế.

**Phương pháp chọn sản phẩm win (tổng hợp 07/12):**
- Bộ lọc cứng trên + sản phẩm đang chạy GMV Max / "Quảng cáo cửa hàng" (tab Shop Ads trong app TikTok — shop đang chi tiền quảng cáo để đẩy sản phẩm đã bán tốt; video của creator có thể được phân phối quảng cáo + hưởng hoa hồng kép).
- Đơn 7 ngày CAO và biểu đồ ĐANG ĐI LÊN (từ chối nếu biểu đồ đi xuống).
- ÍT creator so với số đơn (ít creator + nhiều đơn = win; nhiều creator = bão hòa, loại).
- GMV Max chỉ kiểm tra được trong app TikTok, không kiểm tra được trên web.
- Ưu tiên giá 39–199k (nhất là 49–129k).

**Quy tắc khác:**
- Sản phẩm trên màn hình phải đúng y hệt sản phẩm đã gắn link (cùng loại, cùng màu, cùng mẫu). Không dùng stock khác sản phẩm, không dùng hàng nhái thương hiệu.
- Chỉ nói tính năng có trong trang sản phẩm của shop, đúng từng chữ. Không bịa tính năng.
- Không dùng từ tuyệt đối ("cực kỳ", "số 1", "100%", "tốt nhất", "cam kết").
- Không dùng sản phẩm trông như hàng giả.
- Không dùng vật nguy hiểm (dao, lưỡi sắc, vũ khí, lửa), nhất là cận cảnh.
- Mỗi câu thoại phải mô tả đúng những gì đang diễn ra trên màn hình tại đúng giây đó (đồng bộ giọng-hình).
- An toàn tài khoản là trên hết, trên cả hoa hồng/doanh thu/lượt xem.

**Slot Event (8h30, 11h30, 18h30, 22h30):** phải theo sự kiện/mùa sắp tới (VD Giáng sinh → sản phẩm Giáng sinh). Quét lịch Việt Nam 60 ngày tới mỗi ngày, nghiên cứu trước 30–45 ngày (Tết 45–60 ngày), thử trước 14–28 ngày. Không bịa Event. Nếu không có Event phù hợp thì dùng nhu cầu theo mùa/dọn nhà/mega sale/chiến dịch có lợi đã xác minh; nếu vẫn không có thì báo slot trống và đề xuất thay bằng slot Tối ưu hoa hồng.

**Tuần winner:** Chủ nhật 00h00 xem lại video tuần trước, chọn sản phẩm của video có NHIỀU ĐƠN NHẤT; tuần sau làm 5 video về đúng sản phẩm đó, rải ngẫu nhiên, tối đa 1 video/ngày, nằm trong 10 video/ngày.

## E. TÀI KHOẢN & CÔNG CỤ

- **TikTok:** [Tên tài khoản TikTok — lấy từ khách ở bước setup]. Bạn tự đăng nhập bằng trình duyệt, mình không tự đăng nhập (tránh khóa tài khoản).
- **Flow:** chỉ dùng tài khoản Ultra — [Email Google Ultra 1 — lấy từ khách ở bước setup] và [Email Google Ultra 2 — lấy từ khách ở bước setup], luân phiên đều nhau để chia credit. Không dùng tài khoản Pro cũ.
- **Antigravity:** đúng 1 tài khoản Ultra duy nhất — [Email Google Ultra dùng cho Antigravity — lấy từ khách ở bước setup]. Antigravity KHÔNG luân phiên tài khoản (chỉ Flow luân phiên 2 tài khoản để chia credit).
- **Drive:** thư mục gốc [Thư mục Drive gốc — lấy từ khách ở bước setup] trong Drive của tài khoản Ultra, mọi file đều lưu vào đó.
- **Nhân vật cố định:** nữ, [Bộ ảnh nhân vật cố định (10 ảnh, 10 góc) — lấy từ khách ở bước setup] (tóc dài đen, scrunchie chấm bi, áo voan sáng, phong cách Douyin). Không đổi nhân vật theo video.
- **Giọng đọc:** Voice Studio, voice clone [Voice clone ID — lấy từ khách ở bước setup] ([Tên voice clone — lấy từ khách ở bước setup]), một giọng Việt nhất quán cho mỗi video. Chuẩn âm thanh: normalize −16 LUFS, true peak ≤ −1 dBTP. Lệnh cảm xúc: [pause], [pause 500ms], [pause 1.5s], [emphasis]…[/emphasis], [slow]/[fast], [laughter], [sigh]. Không dùng tag kiểu ElevenLabs hay SSML.

## F. CÁC THAY ĐỔI SO VỚI BẢN GỐC 07/12/2026 19:21

1. **Antigravity dùng đúng 1 tài khoản** (bản gốc ghi luân phiên 2 tài khoản cho cả Flow + Antigravity; quyết định 08/12: chỉ Flow luân phiên 2 tài khoản để chia credit, Antigravity không luân phiên).
2. **Nhạc không trùng chỉ trong cùng một ngày** (bản gốc: "Không dùng cùng một bài cho nhiều video"; quyết định 08/12: quy tắc không trùng nhạc chỉ áp dụng trong cùng ngày).
3. **Âm lượng nhạc ~−10dB là khuyến nghị, không phải ngưỡng FAIL cứng** (quyết định 08/12).
4. **Bổ sung chuẩn âm thanh giọng đọc** −16 LUFS, true peak ≤ −1 dBTP (bản gốc thiếu).
5. **Bổ sung thông số export final** H.264 1080x1920 30fps 15 Mbps, AAC 44.1kHz 192–200 kbps, 30–45s (bản gốc thiếu).
6. **Bổ sung quy tắc trám: không ratio gate**, chỉ ghi lại tỉ lệ T/R/A thực tế (bản gốc thiếu).
7. **Bổ sung ví dụ giá che** 234.000₫ → "chỉ 2xx cá" (bản gốc chỉ có 2 ví dụ).
8. **Khử toàn bộ thông tin tài khoản** thành placeholder dạng [.... — lấy từ khách ở bước setup] (xem mục E).

---
*File này là bản khử thông tin tài khoản của workflow gốc đã gửi trong chat lúc 19:21 ngày 07/12/2026. Khi có quy tắc mới, cập nhật cả file này và các lịch đăng.*

---
name: tiktok-final-qc
description: Final-QC v4.1 cho video TikTok Shop Affiliate — kiểm tra 6 cổng (video, âm thanh, text/phụ đề, nhân vật + giọng đọc, đồng bộ A/V, package/file) trên final sau khi Antigravity dựng xong, lập phiếu QC phieu-qc.md, tối đa 2 lượt fix, chỉ video ĐẠT mới được đăng. Dùng khi Antigravity đã bàn giao final.mp4 cho một video. Đầu ra: phiếu QC ĐẠT — SẴN SÀNG ĐĂNG trong folder slot + báo cáo tổng hợp 10 slot trong folder ngày.
---

# FINAL-QC v4.1 — KIỂM TRA CHẤT LƯỢNG FINAL TIKTOK SHOP AFFILIATE

> **Skill này là Bước 5 trong Quy trình sản xuất (làm video) — bước kiểm tra cuối cùng trước khi video được đăng.**
> Antigravity dựng xong final → chạy Final-QC 6 cổng → ĐẠT thì mới được đăng (xem skill Lưu final — Đăng bài để đăng).
> Chỉ làm theo workflow mới nhất. Workflow cũ (slot cũ, mẫu báo cáo cũ, kiểm tra bằng lệnh `whisper`) đã bị thay thế hoàn toàn — không dùng nữa.
> Skill này KHÔNG chứa bất kỳ thông tin tài khoản nào của khách hàng (không tên tài khoản TikTok, không email Google, không mật khẩu, không voice clone ID/tên, không file nhân vật thật, không Drive folder ID/tên). Các giá trị thuộc về tài khoản được liệt kê ở mục 12 — lấy từ khách hàng lúc setup, không có sẵn trong skill.

---

## 0. Mục đích và vị trí trong workflow

### 0.1. Bước này làm gì
Nhận final từ Antigravity, kiểm tra chất lượng thật kỹ qua **6 cổng**, lập **phiếu QC** (`phieu-qc.md`) cho từng video, gửi fix tối đa 2 lượt nếu có lỗi, và chỉ cho phép đăng video đã **ĐẠT**. Đây là **cửa chặn cuối cùng** — video lỗi mà lọt qua đây thì lên TikTok sẽ bị vi phạm, mất điểm tài khoản, hoặc không bán được hàng.

### 0.2. Khi nào chạy bước này
- Sau khi **Antigravity đã bàn giao final** cho video đó (xem skill Làm Antigravity).
- Chạy **ngay từng video, không chờ cả loạt** — video nào có final thì QC video đó.
- Chạy **trước khung giờ đăng** của slot đó. Đăng muộn vẫn được — **chất lượng hơn lịch**, không hạ chuẩn để kịp giờ.

### 0.3. Đầu vào của bước này (phải có đủ mới làm)
| Đầu vào | Lấy ở đâu | Ghi chú |
|---|---|---|
| `final.mp4` (Antigravity bàn giao) | Folder slot trên Drive (hoặc link Antigravity trả) | Bản đầu tiên; bản sửa là `final_v02.mp4`, `final_v03.mp4` (mục 9) |
| Folder slot trên Drive (đủ tài sản) | Drive (xem skill Làm Drive) | Kịch bản, manifest, clip, trám — để đối chiếu khi QC |
| Kịch bản đã chốt | `script.md` + `script-tagged.md` trong folder slot | Đối chiếu lời thoại, hook, CTA |
| Product ID + SKU hero + PDP | File `product.md` của slot + Showcase TikTok Studio | Đối chiếu sản phẩm trên màn hình, claim, giá che |
| Bộ ảnh nhân vật cố định của kênh | Do khách cung cấp lúc setup (mục 12) | Đối chiếu Character Lock (cổng 4) |
| Voice clone của kênh | Do khách cung cấp lúc setup (mục 12) | Đối chiếu giọng đọc (cổng 4) |

### 0.4. Đầu ra của bước này
| Đầu ra | Vị trí | Ghi chú |
|---|---|---|
| `phieu-qc.md` (1 phiếu / video) | **Folder slot** của video đó trên Drive | Phiếu QC đầy đủ 6 cổng + bảng đồng bộ + lịch sử fix |
| `final.srt` (ASR có timestamp) | Folder slot | Bằng chứng đồng bộ A/V (cổng 5) |
| `bang-dong-bo.md` (bảng đồng bộ) | Folder slot | Đối chiếu từng câu thoại với khung hình |
| Báo cáo tổng hợp 10 slot | **Folder ngày** trên Drive | Tổng hợp cả 10 slot kể cả thiếu/fix/lỗi (mục 10) |
| Trạng thái video | Ghi trong phiếu QC + báo cáo ngày | `ĐẠT — SẴN SÀNG ĐĂNG` hoặc `BÁO LỖI` (mục 1.2) |

### 0.5. Quy tắc làm việc của bước này
- **Chỉ video ĐẠT cả 6 cổng mới được đăng** — không ĐẠT thì không đăng.
- **Tối đa 2 lượt fix / video** (tính cả lượt đã dùng ở Antigravity nếu cùng chu kỳ) — sau 2 lượt vẫn lỗi thì **báo khách, không đăng file chưa kiểm chứng** (mục 9).
- **An toàn tài khoản trên hết** — trên hoa hồng, doanh thu, view, số lượng. Nếu không xác minh được tính tuân thủ thì không đăng.
- **Một video lỗi không dừng các video khác** — mỗi video QC/fix độc lập.
- **Không tin vào lời khai Antigravity thay kiểm tra thực tế** — Antigravity báo "đạt" không có nghĩa là final đạt. Phải tự kiểm tra bằng ffprobe + xem/nghe trên máy.
- **Không hạ chuẩn để đủ số lượng** — video lỗi thì báo lỗi, không đăng video lỗi cho đủ 10 video/ngày.

---

## 1. Phạm vi, khung giờ, trạng thái

### 1.1. Khung giờ — 10 slot / ngày (Asia/Ho_Chi_Minh)
| Loại slot | Khung giờ |
|---|---|
| **Tối ưu hoa hồng** | **0h30, 2h30, 6h30, 13h, 15h30, 20h30** |
| **Event** | **8h30, 11h30, 18h30, 22h30** |

- **0h30 + 2h30: sản phẩm Gen Z** (sản phẩm Gen Z thật sự mua, không nhất thiết Home & Living). **8 slot còn lại: Home & Living.**
- **Slot Event** phải theo sự kiện/mùa sắp tới (ví dụ Giáng sinh → sản phẩm Giáng sinh). Không bịa Event. Nếu không có Event phù hợp thì dùng nhu cầu theo mùa / dọn nhà / mega sale / chiến dịch có lợi đã xác minh; nếu vẫn không có thì báo slot trống và đề xuất thay bằng slot Tối ưu hoa hồng.
- Sản xuất bắt đầu **23h00 hôm trước**, làm đủ 10 video của ngày hôm sau theo thứ tự slot, **0h30 làm trước**.
- Phiếu QC ghi đúng **ngày đăng + slot + loại slot** (Tối ưu hoa hồng hoặc Event).

### 1.2. Trạng thái video
| Trạng thái | Ý nghĩa |
|---|---|
| `CHƯA CÓ FINAL` | Chưa có file final |
| `ĐANG QC` | Đang kiểm tra 6 cổng |
| `ĐANG FIX (1/2)` | Đang fix lượt 1 trên tổng 2 lượt |
| `ĐANG FIX (2/2)` | Đang fix lượt 2 trên tổng 2 lượt (lượt cuối) |
| `BLOCKED` | Bị chặn, không fix được ngay (thiếu quyền / thiếu nguồn / thiếu công cụ — chờ thông tin hoặc chờ khách) |
| `BÁO LỖI` | Đã fix 2 lượt vẫn không đạt — báo lỗi cho khách, **không đăng** |
| `ĐẠT — SẴN SÀNG ĐĂNG` | **Đã đạt cả 6 cổng — được đăng** |

- Chỉ video ở trạng thái **`ĐẠT — SẴN SÀNG ĐĂNG`** mới được đăng.
- Trạng thái đăng là riêng — chỉ ghi "đã đăng" khi có bằng chứng bài đăng tồn tại (xem skill Lưu final — Đăng bài).

### 1.3. Chuẩn kỹ thuật final (áp dụng cho mọi video)
| Hạng mục | Chuẩn |
|---|---|
| Định dạng | MP4, **H.264** |
| Độ phân giải | **1080x1920** (dọc 9:16) |
| FPS | **30fps CFR** (constant frame rate) |
| Bitrate video | **15 Mbps VBR** — cửa sổ chấp nhận **12–18 Mbps** (15 Mbps ±20%) |
| Pixel format | **yuv420p** |
| Màu | **BT.709 / SDR** (không HDR) |
| Faststart | **BẬT** (moov trước mdat — để TikTok đọc nhanh, không lỗi upload) |
| Codec âm thanh | **AAC-LC, 44.1 kHz, stereo** |
| Bitrate âm thanh | **192–200 kbps** (mục tiêu — xem quy tắc NOTE ở mục 3.4) |
| Thời lượng | **30–45 giây** |
| Kích thước file | **≤ 128 MB** (nếu vượt thì làm bản đăng riêng — xem mục 8.4) |
| Tính năng AI khi xuất | **TẮT** AI UHD, deblur, optical flow |

- Chuẩn này được kiểm tra ở **cổng 1** (mục 2) và bằng script `scripts/check-final-qc.py` (mục 11).
- **Script PASS KHÔNG có nghĩa là đạt QC đầy đủ** (mục 11.3) — script chỉ kiểm tra thông số kỹ thuật, không kiểm tra LUFS, CFR đầy đủ, text preset, LUT, nhân vật, đồng bộ A/V.

### 1.4. Thứ tự kiểm tra — rẻ trước, đắt sau
1. **Cổng 1 — Video (kỹ thuật):** chạy ffprobe + script — nhanh nhất, loại ngay file sai chuẩn.
2. **Cổng 2 — Âm thanh:** đo LUFS + nghe.
3. **Cổng 3 — Text / phụ đề:** xem chữ trên màn hình.
4. **Cổng 4 — Nhân vật + giọng đọc:** đối chiếu nhân vật, giọng, clip Flow + trám.
5. **Cổng 5 — Đồng bộ A/V:** chạy ASR, đối chiếu từng câu với khung hình.
6. **Cổng 6 — Package / file:** đủ hồ sơ, SHA256, mở lại Drive xác minh.
- **Không bỏ cổng, không đảo thứ tự kiểm tra kỹ thuật** — cổng 1 làm trước vì rẻ nhất (file sai chuẩn thì không cần xem tiếp).
- **Xem/nghe toàn bộ final** ở kích thước đủ đọc — không chỉ xem thumbnail/keyframe. Ghi mốc lỗi cụ thể (giây nào, lỗi gì).
- Nếu **không có khả năng xem/nghe** → `BLOCKED`, không tự xác nhận.

---

## 2. Cổng 1 — Video (kỹ thuật + chất lượng hình)

### 2.1. Kiểm tra kỹ thuật (ffprobe — bắt buộc)
Chạy ffprobe trên đúng file final; lưu JSON.
```sh
ffprobe -v error -show_streams -show_format -of json "final.mp4"
ffmpeg -v error -xerror -i "final.mp4" -f null -
```

| Kiểm tra | ĐẠT khi... | FAIL khi... |
|---|---|---|
| Định dạng | MP4 | Không phải MP4 |
| Codec video | H.264 | Codec khác (VP9, HEVC, ...) |
| Độ phân giải | 1080x1920 | Sai kích thước, sai tỉ lệ 9:16 |
| FPS | 30fps CFR (avg_frame_rate ≈ r_frame_rate ≈ 30) | Sai fps, hoặc VFR (avg ≠ r) |
| Bitrate video | 12–18 Mbps (track video) | Ngoài 12–18 Mbps |
| Pixel format | yuv420p | Khác (yuv420p10le, nv12, ...) |
| Màu | BT.709 / SDR (color_space, color_transfer, color_primaries = bt709) | HDR (smpte2084, bt2020, ...) hoặc màu khác |
| Faststart | moov trước mdat | mdat trước moov |
| Thời lượng | 30–45s (ghi đến 0,1s) | Ngắn hơn 30s hoặc dài hơn 45s |
| Kích thước file | ≤ 128 MB | Vượt 128 MB (làm bản đăng riêng — mục 8.4) |
| Decode | `ffmpeg -xerror` không báo lỗi | Có lỗi decode, mất tiếng, file hỏng |
| Tính năng AI | Tắt AI UHD / deblur / optical flow | Bật bất kỳ tính năng nào trong 3 cái trên |

- **Về CFR:** so sánh `avg_frame_rate` với `r_frame_rate` là kiểm tra nhanh. Nếu nghi VFR (hai giá trị lệch nhau, hoặc motion giật) thì kiểm tra timestamp từng frame (`ffprobe -show_frames`), không suy CFR chỉ từ hai giá trị fps.
- **Về bitrate video:** chỉ dùng bitrate của **track video**, không dùng bitrate tổng của file (tổng = video + audio, sẽ làm sai lệch kết quả).
- **Về màu:** nếu file không có thông tin màu (color_space/transfer/primaries trống) thì ghi NOTE — không xác minh được BT.709 bằng script, kiểm tra bằng mắt (màu da, màu sản phẩm có tự nhiên không).
- Dùng script `scripts/check-final-qc.py` (mục 11) để kiểm tra tự động các hạng mục trên.

### 2.2. Kiểm tra chất lượng hình (xem toàn bộ video)
| Kiểm tra | ĐẠT khi... | FAIL khi... |
|---|---|---|
| Hook 0–3s | Rõ nhu cầu / vấn đề của khách ngay 3 giây đầu | Hook mờ nhạt, không hiểu video bán gì |
| Sản phẩm xuất hiện | Sản phẩm xuất hiện hợp lý, nhìn rõ, đúng SKU hero (đúng loại, đúng màu, đúng mẫu — đối chiếu PDP) | Sản phẩm sai mẫu/màu, sản phẩm mờ/khó thấy, sản phẩm khác với sản phẩm gắn giỏ |
| Demo | Demo dễ hiểu, thấy rõ sản phẩm hoạt động / kết quả sử dụng | Demo khó hiểu, demo giả (AI biến dạng sản phẩm, giả trải nghiệm), không thấy kết quả |
| Hình ảnh sạch | Không khoảng chết, không khung đen, không cắt vụng, không zoom/hiệu ứng gây nhiễu | Có khung đen, cắt vụng, hiệu ứng làm rối mắt |
| Chuyển cảnh | Mượt, phù hợp nội dung | Giật, nhảy cảnh vô lý |
| CTA | Đúng kịch bản đã chốt, không ép comment bait | CTA sai kịch bản, câu kéo comment ("comment để nhận link", ...) |
| Vật cấm trong hình | Không dao / lưỡi sắc / vật sắc nhọn / vũ khí / lửa, nhất là cận cảnh | Có vật nguy hiểm xuất hiện (dù chỉ 1 khung hình) |
| Hàng giả / nhái | Sản phẩm không trông như hàng giả, không nhái thương hiệu | Sản phẩm trông như hàng giả / nhái logo thương hiệu |

- **Sản phẩm đã bị phạt vì hàng giả thì không bao giờ dùng lại** nếu chưa có phê duyệt của khách + bằng chứng rủi ro. **Tên cấm cụ thể: tai nghe A10 PRO — Product ID `1731387361587463422`** (đã bị phạt hàng giả, video bị gắn cờ vi phạm, mất điểm CHR, kháng cáo bị từ chối). Đối chiếu Product ID từng ký tự trước khi chốt bất kỳ sản phẩm nào.
- **Không yêu cầu mọi cảnh đều có nhân vật** — cảnh chỉ tay / chỉ sản phẩm không cần mặt người.

---

## 3. Cổng 2 — Âm thanh

### 3.1. Chuẩn âm thanh — BẮT BUỘC
| Kiểm tra | Chuẩn | Mức độ |
|---|---|---|
| **Normalize** | **−16 LUFS** | **BẮT BUỘC — không đạt là QC FAIL** |
| **True peak** | **≤ −1 dBTP** | **BẮT BUỘC — không đạt là QC FAIL** |

- Đây là **chuẩn bắt buộc, không phải "tham khảo"** — final không đạt −16 LUFS / true peak ≤ −1 dBTP là **QC FAIL**, phải fix (render lại / normalize lại).
- **Cách đo LUFS / true peak** (bằng ffmpeg loudnorm — đo trên file final, không đo bằng tai):
```sh
ffmpeg -i "final.mp4" -vn -af loudnorm=I=-16:TP=-1.0:LRA=11:print_format=json -f null -
```
Đọc `input_i` (LUFS thực tế) và `input_tp` (true peak thực tế) trong JSON trả về. Ghi cả hai số vào phiếu QC.
- Chấp nhận sai số đo nhỏ quanh −16 LUFS (ghi số đo thật vào phiếu QC; nếu lệch quá 1 LUFS thì fix lại cho đúng chuẩn).

### 3.2. Track giọng — chỉ Voice Studio
| Kiểm tra | ĐẠT khi... | FAIL khi... |
|---|---|---|
| Nguồn giọng | **Chỉ 1 track giọng Voice Studio** — đọc lại 100% lời thoại theo kịch bản đã gắn tag cảm xúc | Còn âm gốc của Flow / footage thật, hoặc có nhạc nền / SFX / âm môi trường lẫn vào |
| Số giọng | **1 giọng Việt duy nhất** trong cả video | **2 giọng chồng nhau** (giọng Flow + giọng Voice Studio cùng phát, hoặc 2 giọng khác nhau) |
| Chất lượng giọng | Rõ, tự nhiên, có cảm xúc, nhấn nhá / ngắt nghỉ theo ngữ nghĩa, đúng nhịp kịch bản | Giọng đều đều như đọc máy, mất âm đầu/cuối câu, clipping (vỡ tiếng), rè, méo tiếng |
| Đồng bộ phụ đề | Phụ đề theo **timestamp của giọng mới** (giọng Voice Studio) | Phụ đề theo timestamp giọng cũ / giọng Flow |
| Âm thanh đầu/cuối | Không mất âm đầu câu đầu tiên, không cắt cụt câu cuối / CTA | Mất âm đầu, cắt cụt câu cuối |

- **Một audio stream không tự chứng minh nguồn Voice Studio** — phải kiểm tra cả project / mapping audio trong Antigravity (track nào đang bật, track nào đã mute). Chỉ đếm số stream thì chưa đủ.
- Nếu thiếu Voice Studio hoặc preset giọng không hợp lệ → `BLOCKED`, không fallback sang voice Flow hay TTS khác.
- **Không dùng nhạc nền / SFX trong final** — final chỉ có giọng đọc. Nhạc nền được thêm lúc đăng trên TikTok Studio (xem skill Lưu final — Đăng bài), không phải trong file final.

### 3.3. Kiểm tra bằng tai (nghe toàn bộ)
- Nghe **toàn bộ** final, không tua nhanh.
- Ghi mốc lỗi cụ thể: giây nào, lỗi gì (ví dụ: "0:12 — giọng bị rè 1 từ", "0:31 — nghe thấy tiếng nhạc nền lẫn vào").
- Nếu nghe thấy bất kỳ âm thanh nào không phải giọng đọc (nhạc, SFX, tiếng môi trường, tiếng ồn) → FAIL cổng 2.

### 3.4. Bitrate âm thanh — quy tắc NOTE (không phải FAIL)
| Trường hợp | Kết luận |
|---|---|
| Audio bitrate **192–200 kbps** | ĐẠT (đúng mục tiêu) |
| Audio bitrate **thấp hơn 192 kbps** | **NOTE, không phải FAIL — khi giọng rõ và ASR đầy đủ.** Ghi chú vào phiếu QC, vẫn ĐẠT cổng 2 nếu các mục khác đạt. |
| Audio bitrate **trên 200 kbps** | **NOTE (ghi chú khác)** — kiểm tra lại render, có thể render sai thông số. Không FAIL chỉ vì bitrate cao, nhưng phải ghi chú và kiểm tra lại thông số xuất. |
| Không đọc được audio bitrate | NOTE — kiểm tra bằng mắt/tai, không FAIL chỉ vì không đọc được. |

- **Quy tắc NOTE này chỉ áp dụng cho bitrate âm thanh.** Nó **không** áp dụng cho chuẩn −16 LUFS / true peak ≤ −1 dBTP ở mục 3.1 — hai chuẩn đó là **bắt buộc, FAIL nếu không đạt**.
- Ví dụ: audio 194 kbps (dưới 200 kbps) nhưng voice rõ, ASR đầy đủ → NOTE, không FAIL. Audio 320 kbps → NOTE khác, kiểm tra lại render.

---

## 4. Cổng 3 — Text / phụ đề

### 4.1. Text preset — BẮT BUỘC
| Thành phần | Thông số |
|---|---|
| **Vị trí** | Text **căn giữa**. Highlight + Subtitle căn giữa tuyệt đối, **x = 540**, chiều rộng tối đa **820px** |
| **Highlight** | y = 390. Font Be Vietnam Pro ExtraBold, 76px → 58px. Màu trắng #FFFFFF, từ khóa vàng #FFD633. **Stroke đen 5px. Shadow đen 0px 4px 6px rgba(0,0,0,0.8)** |
| **Subtitle** | y = 1490. Font Noto Serif Bold, 54px → 44px. **Stroke đen 4px. Shadow đen 0px 3px 4px rgba(0,0,0,0.8)** |
| **Thứ tự render** | Text render **SAU LUT** (LUT áp trước, text vẽ lên sau) |

- **Cả Stroke VÀ Shadow đều BẮT BUỘC cho mọi ký tự — thiếu một trong hai là QC FAIL.** Không có ngoại lệ.
- Kiểm tra **từng dòng text** trên màn hình trong toàn bộ video, không chỉ kiểm tra 1–2 khung hình đầu.
- Text không che mặt nhân vật / không che sản phẩm; tránh vùng caption / giỏ hàng / nút bấm bên phải màn hình.
- Hook text, giá, CTA không chồng chữ lên nhau.
- "TRƯỚC/SAU" chỉ dùng với demo thật, cùng điều kiện quay.

### 4.2. Nội dung text trên màn hình
| Kiểm tra | ĐẠT khi... | FAIL khi... |
|---|---|---|
| Text khớp lời thoại | Chữ trên màn hình đúng từng chữ với lời thoại đang nói tại giây đó | Chữ sai lời, chữ thừa/thiếu, chữ của câu khác |
| Giá trên màn hình | Chỉ ở **dạng giá che** (mục 7.3) và còn đúng với giá live | Giá chính xác, hoặc dạng che không còn đúng với giá live |
| Claim trên màn hình | Mọi claim xuất hiện **đúng từng chữ trên trang sản phẩm (PDP)** | Claim bịa, claim phóng đại, claim không có trên PDP |
| Từ tuyệt đối | Không có "cực kỳ", "số 1", "100%", "tốt nhất", "cam kết", ... | Có từ tuyệt đối |
| Chính tả | Không sai chính tả, không lỗi font, không ký tự lạ | Sai chính tả, lỗi font, ký tự lạ |

### 4.3. LUT — Action 5 ở 35%
| Kiểm tra | ĐẠT khi... | FAIL khi... |
|---|---|---|
| LUT | **Action 5, cường độ đúng 35%** trên mọi cảnh hình (file `Action5-35.cube`) | Sai cường độ (ví dụ 50%, 100%), hoặc không áp LUT |
| Số lần áp LUT | Áp **1 lần duy nhất**, trước text | Áp 2 lần, hoặc áp LUT lên cả text |
| Màu sắc | Màu da tự nhiên, màu sản phẩm đúng với ảnh PDP | Da bị ám màu, sản phẩm đổi màu so với PDP |

- Sai màu nghiêm trọng (da ám màu nặng, sản phẩm đổi màu rõ) → **FAIL**, gửi fix (áp LUT đúng 35%, 1 lần, trước text).
- Kiểm tra màu da / màu SKU trước–sau khi áp LUT để đối chiếu.

---

## 5. Cổng 4 — Nhân vật + giọng đọc + clip Flow / trám

### 5.1. Nhân vật cố định (Character Lock)
- **Một nhân vật cố định cho MỌI video của kênh** (nhân vật do khách cung cấp lúc setup — xem mục 12). **Không đổi nhân vật theo video.**
- Đối chiếu **từng cảnh có mặt người** với bộ ảnh nhân vật đã chốt với khách: cùng một người, cùng phong cách, cùng đặc điểm nhận dạng (khuôn mặt, tóc, trang phục, dáng người).
- **Kiểm tra đúng góc / đặc điểm đã chốt với khách** — nếu khách đã chốt nhân vật ở góc quay / phong cách cụ thể thì video phải đúng góc / phong cách đó.

| Kiểm tra | ĐẠT khi... | FAIL khi... |
|---|---|---|
| Cùng một người | Mọi cảnh có mặt đều là cùng một nhân vật đã chốt | Đổi mặt, đổi người giữa các cảnh trong cùng video |
| Tóc / trang phục | Nhất quán trong cả video, đúng bộ ảnh đã chốt | Đổi tóc, đổi trang phục vô lý giữa các cảnh |
| Tỉ lệ cơ thể | Tự nhiên, nhất quán | Méo tay / méo mặt, tỉ lệ cơ thể sai rõ |
| Khẩu hình | Khẩu hình khớp lời thoại (nếu có cảnh nói trực diện) | Sai khẩu hình rõ so với lời thoại |
| Quyền sử dụng | Ảnh nhân vật là khung hình cắt từ video của chính chủ kênh — chỉ dùng khi có quyền | Dùng hình / giọng người thật khi thiếu quyền |

- **Cảnh chỉ tay / chỉ sản phẩm không cần mặt** — không bắt buộc mọi cảnh đều có mặt nhân vật.
- **Không dùng mặt thật / giọng thật / trẻ em** (trừ khi đã xác minh và được phép).
- **Không dùng hình / giọng người nổi tiếng.**

### 5.2. Giọng đọc — 1 giọng Việt nhất quán
| Kiểm tra | ĐẠT khi... | FAIL khi... |
|---|---|---|
| Một giọng / video | **1 giọng Việt duy nhất** trong cả video — là voice clone của kênh (do khách cung cấp) | **Chồng 2 giọng** (2 giọng cùng phát, hoặc giọng đổi giữa chừng) |
| Nhất quán với kênh | Cùng voice clone đã dùng cho các video khác của kênh | Giọng khác voice clone của kênh |
| Tự nhiên | Có cảm xúc, nhấn nhá, ngắt nghỉ, tốc độ phù hợp hình ảnh (đúng tag cảm xúc trong `script-tagged.md`) | Giọng đều đều, không cảm xúc, không theo tag cảm xúc |
| Lệnh cảm xúc | Chỉ dùng lệnh Voice Studio: `[pause]`, `[pause 500ms]`, `[pause 1.5s]`, `[emphasis]…[/emphasis]`, `[slow]`/`[fast]`, `[laughter]`, `[sigh]` | Tag kiểu ElevenLabs (`[excited]`, `[whispers]`, ...) hoặc SSML bị đọc thành lời |

- Giọng đọc phải **tự nhiên, không bắt chước / tham chiếu giọng của Flow**.
- Phụ đề theo **timestamp của giọng mới** (giọng Voice Studio), không theo timestamp giọng Flow.

### 5.3. Clip Flow + cảnh trám (filler)
- **Flow làm 100% clip theo kịch bản** — clip cho từng cảnh trong kịch bản. Số clip = số cảnh suy ra từ kịch bản (không ép buộc số cảnh cố định).
- **Cảnh trám** là cảnh bổ sung (tìm trên mạng, sản phẩm hiện rõ, ít người) để lấp các đoạn cần thiết, làm video mượt hơn. Cảnh trám **không thay thế** clip kịch bản.

| Kiểm tra | ĐẠT khi... | FAIL khi... |
|---|---|---|
| Đúng SKU | Mọi clip (Flow + trám) đều hiện **đúng sản phẩm đã chốt** — đúng loại, đúng màu, đúng mẫu, đúng SKU | Clip hiện sản phẩm khác (khác mẫu, khác màu, khác thương hiệu) |
| Không chi tiết bịa | Mọi chi tiết trong clip đều có thật, đúng sản phẩm / đúng kịch bản | Clip bịa thêm chi tiết không có thật (tính năng không tồn tại, phụ kiện không kèm theo, kết quả giả) |
| Không chữ trong clip | Clip Flow / trám **không có chữ** (không chữ chạy, không watermark chữ, không subtitle có sẵn) | Clip có chữ (chữ sẽ chồng lên text preset của video) |
| Không lip-sync | Clip Flow **không thoại, không lip-sync** — chỉ âm thanh sản phẩm / hành động / môi trường | Clip có nhân vật mấp máy môi như đang nói (lip-sync) — sẽ lệch với giọng Voice Studio |
| Không demo giả | Demo trong clip là thật (sản phẩm thật hoạt động) | AI biến dạng sản phẩm, giả demo, giả review, giả trải nghiệm |
| Quyền sử dụng | Clip trám có quyền sử dụng (nguồn rõ ràng, không vi phạm bản quyền) | Không xác minh được quyền sử dụng footage → `BLOCKED` |
| Tỉ lệ T/R/A | **Chỉ GHI NHẬN** tỉ lệ thực tế T (clip kịch bản) / R (trám) / A (khác) trên timeline thực của final, theo khung hình | **KHÔNG FAIL / BLOCK vì tỉ lệ** — không có ratio gate (xem mục 8.3) |

- **Không dùng Muse AI để tạo video** — đã bị chặn HTTP 403 (`video_not_available`), kéo dài, nên dùng Google Flow để làm clip.

---

## 6. Cổng 5 — Đồng bộ A/V (lời thoại ↔ hình ảnh)

### 6.1. Quy tắc đồng bộ — BẮT BUỘC
- **Mỗi câu thoại phải mô tả đúng những gì đang diễn ra trên màn hình tại đúng giây đó.**
- Nếu câu thoại nói về A mà hình ảnh đang hiện B → **lỗi đồng bộ, phải fix**.
- Không ép mỗi từ phải có hình minh họa riêng — chỉ cần **mỗi câu** khớp với hình tại giây đó. Lời dẫn / CTA hợp lý (không mô tả trực tiếp một vật cụ thể) thì không bắt buộc phải có hình minh họa riêng.

### 6.2. Cách kiểm tra — ASR có timestamp (faster-whisper)
**Không dùng lệnh `whisper`.** Dùng **faster-whisper** qua script tham chiếu (chỉ tham chiếu đường dẫn / câu lệnh, không copy script vào skill):
- Script: `transcribe.py` trong thư mục kiểm tra của goal (đường dẫn tham chiếu: thư mục `hidden_files/check-25-11/` trong goal TikTok Shop).
- Môi trường: venv `whisper-venv` (trong thư mục làm việc của goal).
- Model: **`faster-whisper-small`**.

```sh
# 1. Trích audio final ra WAV 16kHz mono
ffmpeg -v error -i "final.mp4" -vn -ac 1 -ar 16000 "final-audio.wav"
# 2. Chạy transcribe.py (faster-whisper) trên final-audio.wav để ra file .srt có timestamp
#    (chạy trong venv whisper-venv — xem hướng dẫn trong script tham chiếu)
# 3. Lưu SRT thành final.srt cạnh final.mp4 trong folder slot
```

- **Nếu không chạy được ASR → `BLOCKED`.** Không dùng lời kịch bản thay cho bản chép thực tế (kịch bản là cái "đáng lẽ phải nói", ASR là cái "thực tế đã nói" — hai thứ khác nhau).
- Lưu SRT theo phiên bản final (final đổi version thì chạy ASR lại, không dùng SRT cũ cho file mới).
- **Tái sử dụng transcript chỉ khi audio hash không đổi** — nếu audio không đổi thì dùng lại SRT cũ; nếu audio đổi thì chạy ASR lại.

### 6.3. Đối chiếu — bảng đồng bộ
Đối chiếu **từng đoạn** trong SRT với hình ảnh thực tế + subtitle + lời đã duyệt + voice mới. Lưu **bảng đồng bộ** (`bang-dong-bo.md`) — đủ mọi đoạn lời:

| Start–End | Lời ASR (đã nghe xác minh) | Hình thực tế tại giây đó | Subtitle trên màn hình | Kết luận |
|---|---|---|---|---|
| 0:00–0:03 | "..." | ... | ... | KHỚP / LỆCH — lỗi gì |
| 0:03–0:07 | "..." | ... | ... | KHỚP / LỆCH — lỗi gì |
| ... | ... | ... | ... | ... |

- **Sửa lỗi nhận dạng ASR bằng cách nghe lại** — ASR có thể nghe sai từ (nhất là tên sản phẩm, số liệu). Nghe lại đoạn đó để xác minh lời thật, không tin ASR tuyệt đối.
- Phân biệt **lời mô tả trực tiếp** (phải khớp hình) với **lời dẫn / CTA hợp lý** (không bắt buộc khớp hình cụ thể).
- **FAIL nếu:** lệch nghĩa, sai sản phẩm, sai hành động, lệch khẩu hình / lời thoại so với voice mới, hoặc timing gây hiểu lầm (câu nói xong rồi hình mới hiện, hoặc hình hiện trước câu nói quá lâu).

### 6.4. Khung hình đối chiếu
- Để đối chiếu, trích frame tại các mốc start/end của từng đoạn ASR (ví dụ: `ffmpeg -ss [giây] -i final.mp4 -frames:v 1 frame-[giây].png`).
- Ghi rõ mốc frame đã xem trong bảng đồng bộ (không cần lưu frame vào folder slot — chỉ cần ghi mốc giây đã kiểm tra).

---

## 7. Cổng 6 — Package / file (hồ sơ + Drive)

### 7.1. Đủ file trong folder slot
Folder slot phải có đủ bộ hồ sơ sau (đối chiếu với skill Làm Drive — cấu trúc folder slot):

| File | Bắt buộc? | Ghi chú |
|---|---|---|
| `final.mp4` (hoặc `final_v02.mp4` / `final_v03.mp4` — bản mới nhất) | **Có** | Bản final đã qua QC (hoặc đang QC) |
| `phieu-qc.md` | **Có** | 1 phiếu / video, lưu trong folder slot (mục 8.1) |
| `final.srt` | **Có** | SRT từ ASR có timestamp (cổng 5) |
| `bang-dong-bo.md` | **Có** | Bảng đồng bộ giọng-hình (cổng 5) |
| `script.md` | **Có** | Kịch bản trơn (cho Flow) |
| `script-tagged.md` | **Có** | Kịch bản gắn tag cảm xúc (cho Antigravity) |
| `product.md` | **Có** | Thông tin trang sản phẩm (PDP) — để đối chiếu SKU / claim |
| Clip Flow (`flow-canh-C*.mp4`) | **Có** | Ít nhất 1 clip |
| `canh-tram/` + `manifest-tram.md` | **Có** | Ít nhất 1 cảnh trám + manifest liệt kê |
| SHA256 của final | **Có** | Ghi trong phiếu QC (để đối chiếu khi đăng) |

- Dùng script `scripts/check-final-qc.py` (mục 11) để kiểm tra tự động: final + phiếu QC + SRT + kịch bản + SHA256.
- Thiếu file bắt buộc → FAIL cổng 6, không ĐẠT.

### 7.2. Phiên bản final — không ghi đè bản đã duyệt
| File | Khi nào dùng |
|---|---|
| `final.mp4` | Bản đầu tiên Antigravity bàn giao — đây là **v01** |
| `final_v02.mp4` | Bản sửa sau Final-QC (lượt fix 1) — **không ghi đè `final.mp4`** |
| `final_v03.mp4` | Bản sửa sau Final-QC (lượt fix 2) — **không ghi đè các bản trước** |

- **Không ghi đè bản đã duyệt** — bản đã duyệt giữ nguyên, bản sửa lưu tên mới (để so sánh, để quay lại bản cũ nếu bản mới lỗi hơn).
- **Bản lỗi ghi rõ draft/fix** — không đặt tên final cho bản chưa qua QC (ví dụ: `final-draft.mp4`, `final-fix1.mp4` — chỉ đổi thành `final_v02.mp4` / `final_v03.mp4` khi đã qua QC).
- Phiếu QC ghi rõ đang kiểm tra **bản nào** (tên file + version + SHA256). Đổi version thì chạy QC lại từ đầu trên bản mới (mục 9.3).

### 7.3. Tỉ lệ T/R/A — CHỈ GHI NHẬN, không fail/block
- Đo lại **T/R/A trên timeline thực của final** (theo khung hình, không phải độ dài file nguồn): T = clip theo kịch bản, R = cảnh trám, A = các cảnh khác.
- Ghi **T/R/A thực tế + tỉ lệ R/T** vào phiếu QC.
- **KHÔNG FAIL / BLOCK vì tỉ lệ** — không có ratio gate (cổng tỉ lệ cũ đã bỏ).
- Không có timeline hoặc không xác minh được tỉ lệ → chỉ ghi rõ **CHƯA XÁC MINH tỉ lệ** trong phiếu QC — **không BLOCKED vì lý do tỉ lệ**.
- Chỉ **BLOCKED khi không xác minh được QUYỀN SỬ DỤNG** footage / nhân vật (hai điều kiện tách riêng: tỉ lệ chỉ ghi nhận, quyền sử dụng mới quyết định BLOCKED).

### 7.4. Xác minh trên Drive (bắt buộc)
- **Mở lại Drive, kiểm tra đúng ID / folder / version, kích thước khớp file local, mở được, phát được.** Nếu không xác minh được thì `BLOCKED`.
- Chỉ tạo **bản đăng riêng** nếu master vượt giới hạn tải thực tế (mốc cũ khoảng 128 MB, mục tiêu ≤ 125 MB chỉ khi giới hạn đó còn áp dụng). Giữ nguyên nội dung, thời lượng, 1080x1920, 30fps, H.264 / AAC-LC 44.1kHz; chỉ nén. Kiểm tra lại decode, hình/âm, chữ và đồng bộ trên bản đăng riêng, lưu cạnh master với tên `final-dang-vXX.mp4`. **Không xóa master.** Nếu không cần nén thì dùng master.
- Không tạo folder trùng tên — kiểm tra trùng tên trước khi tạo (Drive cho phép trùng tên); dùng ID folder để phân biệt.

---

## 8. Phiếu QC — `phieu-qc.md` (1 phiếu / video)

### 8.1. Nơi lưu — phân biệt rõ
- **Phiếu QC từng video lưu trong FOLDER SLOT** của video đó (cùng folder với `final.mp4`).
- **Báo cáo tổng hợp 10 slot lưu trong FOLDER NGÀY** trên Drive (mục 10).
- Không lưu phiếu từng video vào folder ngày thay cho folder slot, và không lưu báo cáo tổng hợp vào folder slot.

### 8.2. Mẫu phiếu QC
Mỗi phiếu QC gồm các phần sau (lập ngay khi QC xong, không để dồn cuối ngày):

```markdown
# PHIẾU QC — [ngày DD/MM/YYYY] — Slot [giờ] ([Tối ưu hoa hồng / Event])

## 1. Thông tin video
- Ngày đăng: DD/MM/YYYY — Slot: [giờ] — Loại: [Tối ưu hoa hồng / Event]
- Sản phẩm: [tên sản phẩm] — Product ID: [ID] — SKU hero: [SKU]
- Link PDP: [link] — ID giỏ hàng: [ID]
- Nguồn và thời điểm xác minh sản phẩm: [app TikTok / Studio — ngày giờ]

## 2. Thông tin thương mại (để đối chiếu claim / giá)
- Giá SKU: [giá live] — Voucher / điều kiện: [...]
- Hoa hồng: [% / tiền/đơn] — Điểm sản phẩm / shop: [x / x]
- Số đánh giá / đã bán (nếu thấy): [...]
- Chiến dịch và điều kiện (nếu có): [...]

## 3. File final
- File: [final.mp4 / final_v02.mp4 / final_v03.mp4] — Version: [v01 / v02 / v03]
- Kích thước: [byte] — SHA256: [hash]
- Thời lượng: [xx.x s] — Link Drive: [link]
- Ngày/giờ Antigravity bàn giao: [...] — Số render / retry: [...]

## 4. Thông số kỹ thuật (ffprobe)
- Codec / độ phân giải / FPS / bitrate video / pixel format / màu / faststart / audio / thời lượng / decode
- (Dán JSON ffprobe hoặc bảng kết quả script check-final-qc.py)

## 5. Kết quả từng cổng
| Cổng | Kết quả | Bằng chứng / mốc lỗi |
|---|---|---|
| 1. Video (kỹ thuật + hình) | PASS / FAIL / BLOCKED | ... |
| 2. Âm thanh | PASS / FAIL / BLOCKED | ... (ghi số LUFS + true peak đo được) |
| 3. Text / phụ đề | PASS / FAIL / BLOCKED | ... |
| 4. Nhân vật + giọng đọc + clip | PASS / FAIL / BLOCKED | ... |
| 5. Đồng bộ A/V | PASS / FAIL / BLOCKED | ... (đính kèm bảng đồng bộ mục 6.3) |
| 6. Package / file | PASS / FAIL / BLOCKED | ... (ghi T/R/A thực tế + tỉ lệ R/T) |

## 6. Bảng đồng bộ (đủ mọi đoạn lời)
| Start–End | Lời ASR | Hình thực tế | Subtitle | Kết luận |

## 7. Lịch sử fix
| Lượt | Lỗi (cổng + bằng chứng) | Lệnh sửa gửi Antigravity | File mới | Kết quả kiểm tra lại |
|---|---|---|---|---|
| Fix 1 | ... | ... | final_v02.mp4 | ... |
| Fix 2 | ... | ... | final_v03.mp4 | ... |

## 8. Trạng thái cuối
- Trạng thái: [ĐẠT — SẴN SÀNG ĐĂNG / BÁO LỖI / BLOCKED]
- Lỗi còn lại (nếu có): [...]
- Hành động tiếp theo: [...]
```

- **Không bịa số, không lấy ngày khác thay.** Ghi nguồn và thời điểm đo; phân biệt "không áp dụng", "chưa xác minh", "số 0 thật".
- Ghi tài khoản Flow / job, credit trước/sau hoặc chi phí đo được (nếu có); thời gian bắt đầu/kết thúc, số lần render/fix.
- **Lưu ý về giá trong phiếu QC:** giá trong phiếu QC là giá **nội bộ để đối chiếu** (giá live, giá che). Không viết giá chính xác vào caption / text video — xem quy tắc giá che ở mục 7.3 bên dưới.

### 8.3. Quy tắc giá che — Masked Price v4 (áp dụng cho voice, text trên màn hình, caption)
- **Không bao giờ viết giá chính xác** trong voice, text trên màn hình, caption.
- Giá **70.000–99.000₫**: chỉ nói **"vài chục nghìn"** / **"mấy chục nghìn"**, **không con số**.
- Giá khác: **chữ số đầu + "x" / "xx"** (178.000₫ → "chỉ 1xx cá"; 56.000₫ → "5x cá"; 234.000₫ → "2xx cá").
- **Cấm:** "chỉ còn hơn / chỉ hơn / còn hơn + số", **"chưa đến XXX cá" với XXX là số cụ thể**.
- Dạng che là **gợi ý khoảng giá**, không phải số cụ thể trên trang sản phẩm.
- **Kiểm tra lại giá live ngay trước khi đăng.** Nếu dạng che trong video/caption **không còn đúng** với giá live thì **bỏ dòng giá đó** (không sửa thành giá khác — vì voice trong video vẫn nói dạng cũ, sửa caption sẽ lệch voice).
- Mọi claim khác (tính năng, độ phủ, cách dùng, rating, số lượng đã bán) phải **xuất hiện đúng từng chữ trên trang sản phẩm (PDP)**.

---

## 9. Vòng sửa lỗi (fix) — tối đa 2 lượt / video

### 9.1. Quy tắc fix
- **Tối đa 2 lượt fix tổng cho video** (tính cả lượt đã dùng ở Antigravity nếu cùng chu kỳ) — **không reset khi đổi chat** (đổi conversation Antigravity không reset số lượt fix).
- **Gửi Antigravity một lệnh gom lỗi:** slot, version, timestamp, cổng QC, bằng chứng, kết quả cần sửa — **giữ phần đạt, không tự thay claim/SKU** (chỉ sửa phần lỗi, không sửa phần đã đạt).
- **Không tự sửa thay Antigravity** (không sửa file project của Antigravity bằng tay). Nếu Antigravity báo lỗi trong lúc dựng: mô tả đúng lỗi đó cho Antigravity và bảo nó tự sửa — gửi lỗi đúng nguyên văn + yêu cầu tự sửa. Mỗi lần Antigravity sửa lỗi tính vào 2 lượt fix tổng.
- **Version final tăng dần:** bản đầu `final.mp4` (v01) → fix 1 ra `final_v02.mp4` (v02) → fix 2 ra `final_v03.mp4` (v03). Không ghi đè bản cũ (mục 7.2).

### 9.2. Ghi phiếu QC khi fix
- Ghi vào phiếu QC (mục 8.2, phần 7 — Lịch sử fix): **liệt kê lỗi theo từng cổng** (cổng nào, lỗi gì, bằng chứng, mốc giây), lệnh sửa đã gửi, file mới, kết quả kiểm tra lại.
- Cập nhật trạng thái: `ĐANG FIX (1/2)` → `ĐANG FIX (2/2)` → `ĐẠT — SẴN SÀNG ĐĂNG` hoặc `BÁO LỖI`.

### 9.3. Kiểm tra lại sau mỗi lượt fix
- **Kiểm tra lại TOÀN BỘ 6 cổng trên bản mới** — không chỉ kiểm tra phần đã sửa (bản mới có thể lỗi ở phần khác).
- **Tái sử dụng bằng chứng chỉ khi phần tương ứng không đổi** (ví dụ: chỉ sửa chữ thì không cần đo lại audio — nhưng phải kiểm tra lại chữ và LUT).
- Đổi version thì **chạy ASR lại** (SRT cũ không dùng cho file mới khi audio đổi) và **ghi SHA256 mới** vào phiếu QC.

### 9.4. Hết 2 lượt vẫn lỗi — BÁO LỖI
- **BÁO LỖI, giữ file/log, không đăng** — ghi rõ lỗi còn lại, đã fix 2 lượt, không đăng video này.
- **Các video khác tiếp tục độc lập** — 1 video lỗi không dừng các video khác.
- **Không hạ chuẩn để đủ số lượng** — video lỗi thì báo lỗi, không đăng video lỗi cho đủ 10 video/ngày.
- **Báo khách ngay** (kể cả ban đêm — quy tắc ban đêm chỉ im lặng khi KHÔNG có lỗi): báo rõ video nào (slot + ngày + sản phẩm), lỗi gì, đã fix 2 lượt, không đăng, cần khách làm gì (nếu có).
- **Không đăng file chưa kiểm chứng** — file chưa qua QC, file fix dở, file chưa xác minh đều không được đăng.

---

## 10. Báo cáo tổng hợp 10 slot (folder ngày)

- Lập **báo cáo tổng hợp đủ 10 slot** (kể cả slot thiếu / đang fix / lỗi / chưa có final) sau khi QC xong cả ngày — hoặc tổng hợp dần trong ngày khi khách yêu cầu.
- **Lưu trong folder ngày** trên Drive (không lưu vào folder slot).
- Bảng tổng hợp:

| Slot | Loại | Sản phẩm / Product ID | Giá | Hoa hồng %/đơn | QC / trạng thái | Duration | Link final / phiếu |
|---|---|---|---|---|---|---|---|
| 0h30 | Tối ưu hoa hồng | ... | ... | ... | ĐẠT / ĐANG FIX (1/2) / BÁO LỖI / CHƯA CÓ FINAL | ... | ... |
| ... | ... | ... | ... | ... | ... | ... | ... |
| 22h30 | Event | ... | ... | ... | ... | ... | ... |

- Tổng kết: đã đăng mấy, đang QC mấy, đang fix mấy, blocked mấy, báo lỗi mấy, chưa có final mấy.
- Tỉ lệ đạt lần đầu (số video ĐẠT ngay lần QC đầu / tổng số video đã QC lần đầu), tổng số fix, lỗi lặp lại nhiều nhất, một đề xuất cải tiến cho loạt sau.
- **Không bịa số, không lấy ngày khác thay.** Ghi nguồn và thời điểm đo; phân biệt "không áp dụng", "chưa xác minh", "số 0 thật".
- Báo cáo sản xuất tách với hiệu suất sau đăng (hiệu suất theo video ID, cùng cửa sổ tuổi video — xem skill Lưu final — Đăng bài). Không coi GMV là thu nhập. Không kết luận WIN từ mẫu nhỏ.

---

## 11. Script kèm theo — `scripts/check-final-qc.py`

### 11.1. Dùng để làm gì
Kiểm tra **tự động** 2 thứ trước khi QC thủ công:
1. **File final đạt chuẩn kỹ thuật không** (độ phân giải, fps, codec, bitrate video trong 12–18 Mbps, audio bitrate, thời lượng 30–45s, faststart, file ≤ 128 MB).
2. **Phiếu QC có không và có ghi đúng trạng thái ĐẠT không** (đọc `phieu-qc.md`).

**Cách dùng:**
```bash
python3 scripts/check-final-qc.py /đường/dẫn/đến/folder-slot/
python3 scripts/check-final-qc.py /đường/dẫn/đến/folder-slot/ --qc phieu-qc.md
python3 scripts/check-final-qc.py /đường/dẫn/đến/final.mp4 --qc /đường/dẫn/đến/phieu-qc.md
```

**Kiểm tra:**
- Final có không — lấy **version CAO NHẤT** (`final_vNN.mp4` có số NN lớn nhất; `final.mp4` tính là v01).
- Thông số kỹ thuật bằng ffprobe: H.264, 1080x1920, 30fps CFR (kiểm tra nhanh bằng avg/r fps), yuv420p, BT.709/SDR, **bitrate video 12–18 Mbps**, faststart (moov trước mdat), AAC-LC 44.1kHz stereo, 30–45s, file ≤ 128 MB.
- **Audio bitrate:** thấp hơn 192 kbps là **NOTE** (không FAIL) khi voice rõ và ASR đầy đủ; **trên 200 kbps** cũng là **NOTE** (kiểm tra lại render).
- `phieu-qc.md` có không và có ghi đúng cụm trạng thái **`ĐẠT — SẴN SÀNG ĐĂNG`** không.
- **Chống nhận nhầm "CHƯA ĐẠT" thành ĐẠT:** script loại trừ các cụm phủ định (`CHƯA ĐẠT`, `KHÔNG ĐẠT`, `BÁO LỖI`) **trước**, rồi mới kiểm tra cụm đầy đủ `ĐẠT — SẴN SÀNG ĐĂNG`. **Không bao giờ** kiểm tra bằng substring `"ĐẠT"` rời — vì `"ĐẠT"` xuất hiện trong cả `"CHƯA ĐẠT"`.
- File SRT (ASR) có không; kịch bản (`script.md` + `script-tagged.md`) có không; SHA256 của final có ghi trong phiếu QC không (và có khớp file thật không).

**Kết quả:** in `PASS` / `NOTE` / `FAIL` cho từng hạng mục và kết luận chung. Thoát mã **0** = PASS (đủ điều kiện chuyển sang QC thủ công), **1** = FAIL, **2** = lỗi đầu vào.

**Yêu cầu:** máy đã cài `ffprobe` (thuộc bộ FFmpeg). Nếu không có ffprobe, script báo rõ yêu cầu cài FFmpeg và dừng — không đoán thông số kỹ thuật khi không đo được.

### 11.2. Script này khác gì các script khác
| Script | Thuộc skill | Kiểm tra cái gì |
|---|---|---|
| `verify-final.py` | Quy trình sản xuất | Thông số kỹ thuật của `final.mp4` (riêng file final) |
| `check-slot-folder.py` | Quy trình sản xuất | Folder slot có đủ file không (trước/sau QC) |
| `check-final-package.py` | Lưu final — Đăng bài | Gói final đủ để ĐĂNG không (final + QC ĐẠT + SRT + kịch bản + SHA256) |
| **`check-final-qc.py`** | **Final-QC (skill này)** | **File final đạt chuẩn kỹ thuật + phiếu QC ghi ĐẠT** — kiểm tra tự động phục vụ cổng 1 + cổng 6 |

- Chạy `check-final-qc.py` cho **mọi video** sau khi Antigravity bàn giao final, trước khi QC thủ công các cổng còn lại.

### 11.3. Script PASS KHÔNG có nghĩa là đạt QC đầy đủ
- Script **chỉ kiểm tra thông số kỹ thuật + sự tồn tại của phiếu QC/SRT/kịch bản/SHA256**.
- Script **không kiểm tra**: LUFS / true peak, CFR đầy đủ (chỉ kiểm tra nhanh bằng avg/r fps — nếu nghi VFR phải kiểm tra timestamp từng frame), text preset (Stroke + Shadow), LUT, nhân vật cố định, đồng bộ giọng-hình, claim/PDP, quyền sử dụng.
- **Script PASS chỉ có nghĩa là "đủ điều kiện chuyển sang QC thủ công"**, không phải "ĐẠT — SẴN SÀNG ĐĂNG".
- **Kiểm tra bằng mắt thắng script:** nếu script báo PASS nhưng kiểm tra bằng mắt phát hiện lỗi (sai SKU, sai mặt, chữ thiếu Shadow, giọng chồng nhau, A/V lệch) thì **kiểm tra bằng mắt thắng** — không đăng.

---

## 12. Cần lấy từ khách hàng lúc setup (không có sẵn trong skill)

Skill này không chứa thông tin tài khoản. Khi setup cho khách hàng mới, lấy các thông tin sau từ khách hàng (chỉ lấy, không ghi sẵn giá trị thật vào skill):

| Thông tin cần lấy | Dùng để làm gì |
|---|---|
| Kênh TikTok (tên kênh) | Đối chiếu kênh đăng, kiểm tra Showcase |
| Tài khoản Google có gói Ultra | Làm Flow, Antigravity, Gemini, Drive (Antigravity và Drive dùng cùng 1 tài khoản) |
| Voice clone của kênh (ID và tên voice trong Voice Studio) | Đối chiếu giọng đọc — cổng 4 (1 giọng Việt nhất quán) |
| Bộ ảnh nhân vật cố định của kênh | Đối chiếu nhân vật — cổng 4 (Character Lock, đúng góc/đặc điểm đã chốt) |
| Folder chính trên Drive (tên folder) | Chứa toàn bộ folder ngày và folder slot — cổng 6 |
| Quy tắc riêng của khách hàng (nếu có) | Ví dụ: text preset khác, LUT khác, chuẩn âm thanh khác — ghi đè lên quy tắc mặc định trong skill và ghi rõ đã ghi đè |

**Bảo mật:** không ghi mật khẩu, mã xác minh, hay thông tin đăng nhập vào skill hay bất kỳ file nào của bộ skill. Thông tin đăng nhập chỉ dùng lúc setup qua kênh bảo mật riêng, không lưu trong skill.

---

## 13. Lỗi thường gặp + cách xử lý

### 13.1. Lỗi kỹ thuật / QC
| Lỗi | Dấu hiệu | Xử lý |
|---|---|---|
| **Final sai fps** | ffprobe báo 25fps / 24fps / VFR | QC FAIL cổng 1 — gửi Antigravity fix (render lại đúng 30fps CFR, 1 lượt) |
| **Final sai bitrate** | Bitrate video ngoài 12–18 Mbps | QC FAIL cổng 1 — gửi Antigravity fix (render lại đúng ~15 Mbps) |
| **Final không faststart** | mdat trước moov | QC FAIL cổng 1 — gửi Antigravity fix (xuất lại với +faststart) |
| **File vượt 128 MB** | Kích thước > 128 MB | Làm bản đăng riêng `final-dang-vXX.mp4` (mục 7.4), kiểm tra lại toàn bộ trên bản đó |
| **LUFS / true peak sai chuẩn** | Đo loudnorm lệch −16 LUFS hoặc true peak > −1 dBTP | QC FAIL cổng 2 — gửi Antigravity fix (normalize lại −16 LUFS, true peak ≤ −1 dBTP) |
| **Text thiếu Stroke hoặc Shadow** | Chữ không có Stroke đen hoặc không có Shadow đen | QC FAIL cổng 3 — gửi Antigravity fix (1 lượt); kiểm tra lại toàn bộ chữ trên bản mới |
| **LUT sai cường độ / áp 2 lần** | Màu sai, da bị ám màu, sản phẩm đổi màu | QC FAIL cổng 3 — gửi Antigravity fix (áp LUT đúng 35%, 1 lần, trước text) |
| **Audio có nhạc / SFX / hai giọng chồng** | Nghe thấy nhạc nền, sound effect, hoặc 2 giọng cùng lúc | QC FAIL cổng 2 — gửi Antigravity fix (mute tất cả audio nguồn, chỉ track Voice Studio) |
| **A/V không đồng bộ** | Câu thoại không khớp hình ảnh tại đúng giây | QC FAIL cổng 5 — gửi Antigravity fix (chỉnh timeline theo voice thực tế, dùng B-roll nếu lệch khẩu hình) |
| **Sai SKU / sai nhân vật** | Sản phẩm trong final sai mẫu/màu; mặt nhân vật khác ảnh neo | QC FAIL cổng 4 — gửi Antigravity fix (kiểm tra lại source, đúng SKU/nhân vật) |
| **Clip Flow có chữ / có lip-sync** | Clip có chữ chạy hoặc nhân vật mấp máy môi | QC FAIL cổng 4 — gửi Antigravity fix (làm lại clip đó, hoặc thay bằng cảnh trám đúng) |
| **Không chạy được ASR** | faster-whisper lỗi / không có venv | `BLOCKED` — sửa môi trường ASR rồi chạy lại; không dùng kịch bản thay ASR |
| **Hết 2 lượt fix vẫn lỗi** | Đã fix 2 lần, final vẫn lỗi | `BÁO LỖI`, giữ file/log, không đăng (mục 9.4); báo khách |
| **SHA256 không khớp** | SHA256 file local khác SHA256 trong phiếu QC | File tải lỗi hoặc nhầm version — tải lại / kiểm tra đúng version; không dùng file lỗi |
| **Thiếu phiếu QC / thiếu SRT** | Không có `phieu-qc.md` hoặc `final.srt` trong folder slot | FAIL cổng 6 — lập phiếu / chạy ASR rồi QC lại; không ĐẠT khi thiếu hồ sơ |

### 13.2. Quy tắc an toàn và chống vi phạm (áp dụng khi QC)
- **An toàn tài khoản trên hết** — trên hoa hồng, doanh thu, view, số lượng.
- On-screen product = đúng sản phẩm đã gắn link; chỉ claim đúng PDP từng chữ; không tuyệt đối ("cực kỳ", "số 1", "100%", "tốt nhất", "cam kết"); không hàng nhái; không vật nguy hiểm (dao/lưỡi/vật sắc/vũ khí/lửa, đặc biệt cận cảnh).
- Không mặt/giọng người thật/trẻ em trừ khi đã xác minh và được phép.
- Nếu không xác minh được tính tuân thủ thì **KHÔNG ĐĂNG — báo khách**.
- Nếu một câu hỏi về chính sách **không được giải quyết bằng quy tắc đã lưu**, kiểm tra **trang chính sách chính thức của TikTok / TikTok Shop (Việt Nam) trước**. Nếu không xác minh được tính tuân thủ thì **KHÔNG ĐĂNG**.

---

## 14. Checklist tổng — mỗi video (QC xong mới ĐẠT)

### Trước khi QC
- [ ] Đã có `final.mp4` trong folder slot (đúng slot, đúng ngày).
- [ ] Đã có đủ tài sản đối chiếu: `script.md`, `script-tagged.md`, `product.md`, clip Flow, `canh-tram/` + `manifest-tram.md`.
- [ ] Đã có bộ ảnh nhân vật + voice clone của kênh để đối chiếu (mục 12).

### Cổng 1 — Video
- [ ] ffprobe: H.264, 1080x1920, 30fps CFR, yuv420p, BT.709/SDR, bitrate video 12–18 Mbps, faststart, 30–45s, ≤ 128 MB, decode không lỗi.
- [ ] Script `check-final-qc.py` PASS (hoặc đã ghi rõ NOTE).
- [ ] Hook 0–3s rõ; sản phẩm đúng SKU; demo dễ hiểu; không khung đen/cắt vụng; CTA đúng kịch bản; không vật nguy hiểm; không hàng giả/nhái.

### Cổng 2 — Âm thanh
- [ ] Đo loudnorm: **−16 LUFS, true peak ≤ −1 dBTP** (ghi số đo vào phiếu QC).
- [ ] Chỉ 1 track giọng Voice Studio; không nhạc/SFX/âm nguồn; không 2 giọng chồng; không mất âm đầu/cuối; không clipping.
- [ ] Audio bitrate: 192–200 kbps, hoặc NOTE nếu thấp hơn (giọng rõ + ASR đầy đủ) / cao hơn (kiểm tra lại render).

### Cổng 3 — Text / phụ đề
- [ ] Mọi dòng text: căn giữa, **đủ Stroke đen VÀ Shadow đen** (thiếu 1 trong 2 = FAIL).
- [ ] Text khớp lời thoại, đúng PDP, không từ tuyệt đối, không sai chính tả.
- [ ] **LUT Action 5 đúng 35%**, áp 1 lần, trước text; màu da/sản phẩm tự nhiên.

### Cổng 4 — Nhân vật + giọng đọc + clip
- [ ] Cùng 1 nhân vật xuyên suốt, đúng góc/đặc điểm đã chốt; không méo tay/mặt; không sai khẩu hình.
- [ ] 1 giọng Việt nhất quán (voice clone của kênh); không chồng 2 giọng; không tag ElevenLabs/SSML bị đọc thành lời.
- [ ] Clip Flow + trám: đúng SKU, không chi tiết bịa, không chữ trong clip, không lip-sync, có quyền sử dụng.

### Cổng 5 — Đồng bộ A/V
- [ ] Đã chạy faster-whisper (script `transcribe.py`, venv `whisper-venv`, model `faster-whisper-small`) ra `final.srt` — **không dùng lệnh `whisper`**.
- [ ] Bảng đồng bộ `bang-dong-bo.md` đủ mọi đoạn lời; mọi câu thoại khớp hình tại đúng giây đó.

### Cổng 6 — Package / file
- [ ] Đủ bộ hồ sơ trong folder slot: final + `phieu-qc.md` + `final.srt` + `bang-dong-bo.md` + kịch bản + `product.md` + clip + trám.
- [ ] SHA256 trong phiếu QC khớp file final thật.
- [ ] T/R/A đã ghi nhận vào phiếu QC (không fail vì tỉ lệ).
- [ ] Đã mở lại Drive xác minh: đúng ID/folder/version, kích thước khớp, mở được, phát được.

### Sau QC
- [ ] Phiếu QC đã lập đầy đủ 6 cổng + bảng đồng bộ + lịch sử fix.
- [ ] Trạng thái cuối: **`ĐẠT — SẴN SÀNG ĐĂNG`** (mới được đăng) hoặc **`BÁO LỖI`** (đã fix 2 lượt, không đăng, đã báo khách).
- [ ] Báo cáo tổng hợp 10 slot đã cập nhật trong folder ngày.

---

*Bộ skill này theo workflow mới nhất (cập nhật 07/12/2026). Workflow cũ không đưa vào. Bộ skill không chứa bất kỳ thông tin tài khoản nào. Khi có quy tắc mới, cập nhật cả bộ skill này và workflow.*

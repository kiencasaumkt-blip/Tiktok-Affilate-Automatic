# README — Bộ plugin TikTok Shop Affiliate

Bộ skill cho một Muse khác làm video TikTok Shop Affiliate theo đúng workflow đã chốt: 10 video/ngày, làm video bằng Google Flow + Antigravity, Final-QC 6 cổng, đăng qua TikTok Studio gắn giỏ hàng.

## 1. Plugin này là gì, dùng cho ai

- **Dùng cho ai:** một Muse (AI agent) được giao làm kênh TikTok Shop Affiliate — từ chọn sản phẩm, viết kịch bản, làm video, dựng, QC, đến đăng bài và thông báo.
- **Gồm 2 đợt:** đợt 1 có 10 skill (zip), đợt 2 bổ sung 4 gói (workflow tổng, Final-QC viết lại, prompt Gemini/Antigravity, skill Làm Antigravity). Tổng cộng **14 zip**.
- **Không có trong plugin:** skill **setup môi trường** (đăng nhập Google/TikTok, tạo folder Drive gốc, cài skill vào Antigravity). Bước setup do người dùng làm sau, rồi mới dùng bộ plugin này. Đừng tìm skill setup trong các zip — nó không tồn tại ở đây.

## 2. Quy tắc chung (áp dụng cho toàn bộ plugin)

- **NO ACCOUNT INFO — không có bất kỳ thông tin tài khoản thật nào trong bất kỳ skill nào:** không tên tài khoản TikTok, không email Google, không mật khẩu, không voice clone ID/tên, không file nhân vật thật, không Drive folder ID/tên. Mọi giá trị thuộc về tài khoản đều lấy từ khách hàng ở bước setup, không có sẵn trong skill.
- **An toàn tài khoản là trên hết** — trên cả hoa hồng, doanh thu, lượt xem, số lượng video.
- **Mỗi video có một conversation Antigravity riêng.** Không bao giờ dùng chung một conversation cho nhiều video. Trong mỗi conversation mới: cài Voice Studio TRƯỚC, kiểm tra health OK rồi mới dựng.
- **Chỉ đăng video ĐẠT Final-QC** (`ĐẠT — SẴN SÀNG ĐĂNG`). Không hạ chất lượng để kịp giờ — muộn thì đăng muộn sau khi QC đạt.
- **Tối đa 2 lượt fix / video** (tính cả lượt đã dùng ở Antigravity). Sau 2 lượt vẫn lỗi thì báo lỗi, không đăng.
- **Không repost video cũ.** Mỗi video phải có hook/góc/demo thật sự khác nhau.
- **Mọi claim về sản phẩm phải có đúng từng chữ trên trang sản phẩm của shop (PDP).** Không bịa tính năng, không dùng từ tuyệt đối ("cực kỳ", "số 1", "100%", "tốt nhất", "cam kết").
- **Không bao giờ viết giá chính xác** vào kịch bản/caption/text — chỉ dùng dạng CHE v4 (xem skill Viết kịch bản §6 và skill Prompt Gemini & Antigravity).
- **Nhạc:** chỉ nhạc có bản quyền trong thư viện TikTok Studio; nhạc remix Việt/Trung đang hot trend, hợp nội dung/mood; không phonk, không chill; ưu tiên không lời; không dùng trùng một bài trong cùng một ngày.
- **Caption:** ngắn, 2–3 dòng, giật gân, hài hước. **Hashtag: đúng 5**, rộng theo chủ đề đời sống — không hashtag tên sản phẩm, không hashtag sale/shop.
- **Không tích ô nội dung do AI tạo** khi đăng (TikTok có thể tự gắn nhãn). Bật khai báo nội dung quảng bá.
- **Sau mỗi bài đăng đã xác minh, nhắn đúng 1 dòng:** "Mình đã đăng video khung giờ [X], sản phẩm là [Y] — [Link video]." Từ 0h–5h: không có lỗi thì không nhắn, chỉ nhắn khi có lỗi.
- **Lưu trạng thái sau mỗi bước** (chọn sản phẩm → viết kịch bản → Flow → Drive → Antigravity → QC → đăng → thông báo) để gián đoạn thì tiếp tục được từ bước dừng, không làm lại từ đầu.

## 3. Quy trình làm việc — thứ tự dùng skill

Sản xuất bắt đầu **23h00 hôm trước**, làm đủ 10 video của ngày hôm sau theo thứ tự slot, **0h30 làm trước**. Khung giờ đăng (Asia/Ho_Chi_Minh): tối ưu hoa hồng 0h30, 2h30, 6h30, 13h, 15h30, 20h30; Event 8h30, 11h30, 18h30, 22h30. Slot 0h30 + 2h30 là sản phẩm Gen Z; 8 slot còn lại là Home & Living.

| Bước | Skill (zip) | Đầu vào | Đầu ra |
|---|---|---|---|
| 0. Khung tổng | `workflow-tong.zip` — `workflow.md` | — | Toàn bộ workflow đã chốt (lịch, quy trình, quy tắc) trong 1 file để đối chiếu nhanh |
| 0. Lịch | `tiktok-lich-dang-san-xuat.zip` | Lịch đăng ngày | Khung giờ + quy tắc tổng của ngày sản xuất |
| 1. Chọn sản phẩm | `tiktok-chon-san-pham.zip` | Nhu cầu slot (Gen Z / Home & Living / Event) | Sản phẩm đã chốt + `product.md` (PDP ghi đúng từng chữ) |
| 2. Viết kịch bản | `tiktok-viet-kich-ban.zip` + `tiktok-prompt-gemini-antigravity.zip` | Sản phẩm đã chốt | `script.md` (bản thường, cho Flow) + `script-tagged.md` (bản gắn lệnh cảm xúc, cho Antigravity) |
| 3. Làm video Flow | `tiktok-lam-video-flow.zip` | `script.md` | Clip Flow `flow-canh-C[N]-v[NN].mp4` + `manifest-flow.md` + cảnh trám `canh-tram/` + `manifest-tram.md` |
| 4. Drive | `tiktok-lam-drive.zip` | Kịch bản, clip, trám | Folder slot đầy đủ trên Drive, sẵn sàng bàn giao cho Antigravity |
| 5. Antigravity dựng | `tiktok-lam-antigravity.zip` | Folder slot trên Drive | `final.mp4` trong folder slot |
| 6. Final-QC | `tiktok-final-qc.zip` | `final.mp4` | Phiếu QC `phieu-qc.md` ĐẠT + `final.srt` + `bang-dong-bo.md` |
| 7. Lưu final + đăng | `tiktok-luu-final-dang-bai.zip` + `tiktok-quy-trinh-dang-bai.zip` | Final ĐẠT QC | Video đã đăng có giỏ hàng + link đã xác minh + thông báo 1 dòng |
| Xuyên suốt | `tiktok-nhan-vat-giong-doc.zip` | — | Nhân vật cố định + giọng đọc nhất quán cho mọi video |
| Xuyên suốt | `tiktok-chon-nhac-va-van-hanh.zip` | — | Nhạc nền + vận hành (luân phiên tài khoản Flow, lưu trạng thái, xử lý lỗi) |
| Khung tổng | `tiktok-quy-trinh-san-xuat.zip` | — | Quy trình sản xuất chi tiết từng bước (bước 1–5: chọn sản phẩm → kịch bản → Flow → Antigravity → Final-QC) |

## 4. Danh mục file

Số dòng đo thực tế bằng `wc -l` trên file đã giải nén (đợt 2 kiểm tra ngày 08/12/2026).

### 4.1. Đợt 1 — 10 zip, SKILL.md tổng 5.350 dòng

| Zip | Skill | SKILL.md (dòng) | Script kèm theo |
|---|---|---|---|
| `tiktok-lich-dang-san-xuat.zip` | Lịch đăng và sản xuất | 420 | — |
| `tiktok-quy-trinh-san-xuat.zip` | Quy trình sản xuất (chi tiết từng bước) | 624 | `scripts/check-slot-folder.py` (130 dòng), `scripts/verify-final.py` (320 dòng) |
| `tiktok-quy-trinh-dang-bai.zip` | Quy trình đăng bài | 592 | `scripts/check-caption.py` (195 dòng), `scripts/masked-price.py` (85 dòng) |
| `tiktok-chon-san-pham.zip` | Chọn sản phẩm | 774 | `scripts/check-product.py` (296 dòng), `scripts/win-index.py` (257 dòng) |
| `tiktok-viet-kich-ban.zip` | Viết kịch bản | 538 | `scripts/check-script.py` (205 dòng), `scripts/check-tagged.py` (209 dòng) |
| `tiktok-lam-video-flow.zip` | Làm video bằng Flow | 553 | `scripts/check-flow-clips.py` (192 dòng), `scripts/flow-prompt.py` (109 dòng) |
| `tiktok-lam-drive.zip` | Làm Drive | 470 | `scripts/check-drive-folder.py` (165 dòng), `scripts/make-manifest.py` (196 dòng) |
| `tiktok-luu-final-dang-bai.zip` | Lưu final / Đăng bài | 630 | `scripts/check-final-package.py` (336 dòng), `scripts/make-notify.py` (94 dòng) |
| `tiktok-nhan-vat-giong-doc.zip` | Nhân vật / Giọng đọc | 440 | `scripts/check-character.py` (168 dòng), `scripts/check-voice-tags.py` (142 dòng) |
| `tiktok-chon-nhac-va-van-hanh.zip` | Chọn nhạc / Vận hành | 309 | `scripts/check-music.py` (159 dòng), `scripts/log-music.py` (132 dòng) |

### 4.2. Đợt 2 — 4 zip

| Zip | Nội dung | File (dòng) |
|---|---|---|
| `workflow-tong.zip` | Workflow tổng đã khử account info | `workflow-tong/workflow.md` (119 dòng, 14 placeholder dạng "[… — lấy từ khách ở bước setup]") |
| `tiktok-final-qc.zip` | Final-QC v4.1 viết lại hoàn toàn | `tiktok-final-qc/SKILL.md` (636 dòng), `tiktok-final-qc/scripts/check-final-qc.py` (381 dòng) |
| `tiktok-prompt-gemini-antigravity.zip` | Prompt nguyên văn dùng chung | `tiktok-prompt-gemini-antigravity/SKILL.md` (218 dòng), `tiktok-prompt-gemini-antigravity/prompts.md` (113 dòng: prompt v3 + guardrail giá + prompt #2 + prompt Antigravity v2) |
| `tiktok-lam-antigravity.zip` | Làm Antigravity (dựng video) | `tiktok-lam-antigravity/SKILL.md` (529 dòng), `tiktok-lam-antigravity/scripts/check-antigravity-command.py` (276 dòng), `tiktok-lam-antigravity/scripts/verify-final.py` (320 dòng) |

### 4.3. Tổng toàn bộ plugin

- **14 zip**, SKILL.md tổng **6.733 dòng** (đợt 1: 5.350 + đợt 2: 636 + 529 + 218), cộng `workflow.md` 119 dòng và `prompts.md` 113 dòng.
- **21 script Python** kiểm tra (đợt 1: 18, đợt 2: 3).

## 5. Khi 2 skill chồng chéo — skill nào là chuẩn

- **Quy trình sản xuất vs Lịch đăng và sản xuất:** `tiktok-quy-trinh-san-xuat` là quy trình chi tiết từng bước (5 bước làm video đến khi đạt QC). `tiktok-lich-dang-san-xuat` là lịch/khung giờ + quy tắc tổng của ngày sản xuất. Hai skill không mâu thuẫn: cần chi tiết từng bước thì theo Quy trình sản xuất; cần khung giờ/lịch thì theo Lịch đăng và sản xuất.
- **Quy trình đăng bài vs Lưu final / Đăng bài:** `tiktok-quy-trinh-dang-bai` là quy trình đăng (kiểm tra trước khi đăng → caption → hashtag → nhạc → giá che → giỏ hàng → đăng → xác minh → thông báo). `tiktok-luu-final-dang-bai` bao quát cả lưu final + QC + đăng + thông báo. **Phần QC chi tiết lấy theo skill `tiktok-final-qc` (đợt 2)** — đó là bản Final-QC v4.1 viết lại hoàn toàn, chuẩn mực cho cả plugin; phần QC trong skill Lưu final chỉ là tóm tắt áp dụng.
- **Prompt:** prompt v3, guardrail giá, prompt #2 và prompt Antigravity v2 có mặt ở nhiều skill (Viết kịch bản, Quy trình sản xuất, Lịch đăng và sản xuất) — **bản chuẩn dùng chung là skill `tiktok-prompt-gemini-antigravity` (`prompts.md`)**. Các skill đợt 1 đã được trỏ chéo sang bản này (đợt 2, xem mục 8).
- **Kịch bản:** Flow chỉ nhận bản thường (`script.md`); Antigravity chỉ nhận bản tagged (`script-tagged.md`). Không gửi nhầm.

## 6. File dùng chung và tên file chuẩn

- **`scripts/verify-final.py` chỉ có 1 bản duy nhất** dùng chung cho toàn bộ plugin — kiểm tra thông số kỹ thuật của `final.mp4` (độ phân giải, fps, CFR, codec, bitrate, màu yuv420p/BT.709, faststart, thời lượng, kích thước file). Bản này có mặt ở 2 zip (`tiktok-lam-antigravity` và `tiktok-quy-trinh-san-xuat`), **nội dung 2 bản giống hệt nhau (đã diff kiểm chứng)**. Script PASS chỉ có nghĩa là "đủ điều kiện chuyển sang QC thủ công", không phải "ĐẠT — SẴN SÀNG ĐĂNG".
- **Tên file chuẩn trong folder slot** (xem skill Làm Drive §3.1, §3.3, §7.1):
  - Kịch bản: `script.md`, `script-tagged.md`; sản phẩm: `product.md`; ảnh hero: `hero-[sku].png`; storyboard: `storyboard-[sku].md`.
  - Clip Flow: `flow-canh-C[N]-v[NN].mp4` + `manifest-flow.md`; trám: `canh-tram/tram-[NN].mp4` + `canh-tram/manifest-tram.md`.
  - Final: `final.mp4` (bản đầu), `final_v02.mp4` / `final_v03.mp4` (bản sửa — không ghi đè `final.mp4`).
  - Hồ sơ QC: `phieu-qc.md`, **`final.srt`** (SRT từ ASR có timestamp — bằng chứng đồng bộ A/V, cổng 5), **`bang-dong-bo.md`** (bảng đối chiếu từng câu thoại với khung hình, cổng 5).
- **Cấu trúc folder:** folder ngày → folder slot `video [giờ]` (ví dụ: `video 0h30`, `video 13h`) → file ở gốc folder slot, trám trong subfolder `canh-tram/`.
- **`check-flow-clips.py` (skill Làm video Flow):** lệch thời lượng từng cảnh so với scaffold (cho phép ±0,5s) là **WARNING, không phải FAIL** — theo thiết kế sẵn có và skill §11.2. Chỉ lỗi thật (sai định dạng, thiếu clip, sai tên) mới FAIL.

## 7. Skill hashtag + nhạc gọn KHÔNG tồn tại — vì sao

Không có skill riêng gọn về hashtag + nhạc trong bộ plugin, và đó là quyết định có chủ ý (đợt 2). Toàn bộ nội dung hashtag + nhạc đã có đầy đủ trong **3 skill đợt 1**:

- `tiktok-quy-trinh-dang-bai` (§3–§6: caption, hashtag, nhạc nền, giá che),
- `tiktok-luu-final-dang-bai` (§6–§9: caption, hashtag, nhạc, giá che lúc đăng),
- `tiktok-chon-nhac-va-van-hanh` (§1: chọn nhạc + vận hành),

kèm 4 script kiểm tra: `check-caption.py`, `masked-price.py`, `check-music.py`, `log-music.py`.

Tạo thêm một skill gọn thứ 4 chỉ tạo ra bản sao thứ 4 của cùng một bộ quy tắc — sau này sửa một chỗ sẽ lệch ba chỗ còn lại. Cần tra hashtag/nhạc thì đọc 3 skill trên; không tìm skill hashtag/nhạc riêng trong plugin.

## 8. Lưu ý hashtag

- Hashtag cấm khi đăng: **không** dùng `#TikTokShop`, `#TikTokShop1212`, `#SaleToChotNam` hay hashtag sale/linh tinh; chỉ dùng đúng 5 hashtag rộng theo chủ đề đời sống.
- **`#CuocDuaVideoThang11` KHÔNG còn cấm** — chiến dịch tháng 11 đã kết thúc ngày 30/11/2026. Nếu thấy hashtag này trong danh sách cấm ở tài liệu cũ thì đó là nội dung cũ, không áp dụng nữa. (Script `check-caption.py` trong skill Quy trình đăng bài đã ghi rõ điểm này.)

## 9. Cách cài đặt (cho Muse mới nhận plugin)

1. Lấy thông tin tài khoản từ khách hàng ở bước setup (bước này không có trong plugin — xem mục 1).
2. Giải nén từng zip thành một skill (mỗi zip là một thư mục skill: `SKILL.md` + `scripts/` nếu có). Giữ nguyên tên thư mục trong zip.
3. Đọc `workflow-tong/workflow.md` trước để nắm toàn bộ workflow, rồi đọc skill của bước đang làm.
4. Khi có quy tắc mới: cập nhật cả skill liên quan **và** `workflow.md` — không để hai nơi lệch nhau.
5. Chạy script kiểm tra của từng bước trước khi chuyển bước tiếp theo (xem mục 15 trong từng skill để biết script nào dùng khi nào).

## 10. Lịch sử đồng bộ đợt 2 (08/12/2026)

Đợt 2 đã đồng bộ lại bộ đợt 1 (chỉ sửa những chỗ phục vụ đồng bộ, không sửa quy tắc khác):

1. **Kiểm tra trích dẫn chéo:** mọi trích dẫn trong đợt 1 trỏ tới skill Làm Antigravity / skill Final-QC / `scripts/verify-final.py` đều trỏ đúng tên skill đã có ở đợt 2 — **không có trích dẫn gãy**. Bổ sung thêm 4 dòng trỏ chéo tới bản prompt chuẩn dùng chung (skill Prompt Gemini & Antigravity — `prompts.md`): skill Viết kịch bản §2.2 (prompt v3) và §3.2 (prompt #2); skill Quy trình sản xuất §6.4 và skill Lịch đăng và sản xuất §4.4.4 (prompt Antigravity v2).
2. **Đồng bộ tên file `final.srt` + `bang-dong-bo.md`** (tên đã chốt): skill Làm Drive trước đây chưa hề nhắc tới 2 file này — đã bổ sung vào bảng tên file (§3.1), bảng "file nào ở đâu" (§3.3), mục upload sau Antigravity (§5.5) và checklist folder slot (§7.1); script `check-drive-folder.py` thêm 2 cảnh báo (WARNING, không FAIL) khi thiếu 2 file này sau QC. Skill Lưu final trước đây chỉ viết chung "SRT"/"bảng đồng bộ" — đã ghi rõ tên `final.srt` / `bang-dong-bo.md` ở bảng đầu ra (§0.4), §2.3, §3.3, §3.5 và §15.1; script `check-final-package.py` nay yêu cầu đúng `final.srt` (file `.srt` tên khác sẽ báo lỗi và yêu cầu đổi tên) và kiểm tra thêm `bang-dong-bo.md` (thiếu là FAIL, như thiếu SRT).
3. **`check-flow-clips.py`: giữ WARNING** cho lệch thời lượng từng cảnh (xem mục 6) — không đổi thành FAIL.
4. **Zip đã đóng lại sau khi sửa (5 zip, đã giải nén + diff verify IDENTICAL):** `tiktok-lam-drive.zip`, `tiktok-luu-final-dang-bai.zip`, `tiktok-viet-kich-ban.zip`, `tiktok-quy-trinh-san-xuat.zip`, `tiktok-lich-dang-san-xuat.zip`. 5 zip đợt 1 còn lại không sửa.
5. **Kiểm tra 0 account info:** grep toàn bộ cây plugin (cả 14 zip đã giải nén) — 0 tên tài khoản TikTok, 0 email Google, 0 mật khẩu, 0 voice clone ID/tên, 0 file nhân vật thật, 0 Drive folder ID/tên.

---
*README này thuộc đợt 2 của bộ plugin (08/12/2026). Số dòng trong mục 4 đo thực tế từ file trong zip; nếu sửa skill thì cập nhật lại số dòng ở đây.*

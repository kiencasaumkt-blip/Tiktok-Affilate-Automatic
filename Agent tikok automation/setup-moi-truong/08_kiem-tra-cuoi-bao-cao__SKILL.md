---
name: tiktok-setup-08-kiem-tra-cuoi-bao-cao
description: Bước 08 setup môi trường (bước cuối) — kiểm tra cuối đủ 11 mục (tài khoản, folder, project, skill, 38 file, ảnh nhân vật) rồi gửi khách 1 báo cáo tổng kết setup. Không báo cáo "setup xong" khi chưa đủ 11/11.
---

# BƯỚC 08 — KIỂM TRA CUỐI + BÁO CÁO TỔNG KẾT

> Bước trước: tất cả các bước 00–07 đã xong (kiểm tra cuối chỉ làm được khi mọi bước trước đã xong).
> Bước tiếp theo: không còn bước setup nào — setup hoàn tất thì chuyển sang chạy pipeline cho khách theo các skill trong bộ plugin.

## 8.1. Mục tiêu
- Xác minh toàn bộ setup đã hoàn tất đúng (đủ 11 mục).
- Gửi khách 1 báo cáo tổng kết setup.

## 8.2. Điều kiện đầu vào
- Tất cả các bước 00–07 đã làm xong (mỗi bước đã xác minh xong theo skill của bước đó).

## 8.3. Kiểm tra cuối (11 mục — phải đạt đủ mới báo xong)
Kiểm tra lần lượt đủ 11 mục sau. Mục nào chưa đạt thì sửa/xử lý rồi kiểm tra lại — **không báo cáo "setup xong" khi chưa đủ 11/11**.

1. TikTok đã đăng nhập đúng tài khoản khách gửi.
2. Google đã đăng nhập đúng tài khoản; tài khoản chọn cho Antigravity + Drive là tài khoản gói cao nhất (đã kiểm tra trên Gemini web).
3. Folder tổng "Tiktok Automation" đã tạo trong Drive của tài khoản đã chọn.
4. Folder "Skill antigravity" đã tạo, có đủ file Editfortiktok đã giải nén.
5. Folder voice-backup đã tạo (đủ 3 file nếu khách đã có video; khách mới chưa có video thì chưa có ref-audio.mp3 — tạo sau khi đăng video đầu tiên).
6. Project Antigravity "Tiktok Automation" đã tạo, đã link đúng folder Drive.
7. 3 skill đã cài trong Antigravity (Remotion, Voice Studio, Editfortiktok).
8. Gemini đã cài skill humanizer.
9. 38 file skill đã tải lên Muse và Muse đọc được.
10. 10 ảnh nhân vật đã nhận đủ, xác định được nam/nữ.
11. Báo cáo tổng kết cho khách (tài khoản nào, folder nào, project nào, skill nào đã xong).

## 8.4. Báo cáo tổng kết setup cho khách
- Sau khi kiểm tra cuối đạt đủ 11 mục (mục 8.3), gửi khách **1 báo cáo tổng kết** gồm:
  - Tài khoản TikTok nào đã đăng nhập.
  - Tài khoản Google nào đã đăng nhập; tài khoản nào làm Antigravity + Drive (tài khoản gói cao nhất — gói nào).
  - Folder gốc "Tiktok Automation" trong Drive của tài khoản nào.
  - Project Antigravity "Tiktok Automation" (đã link đúng folder Drive).
  - Skill đã cài: 3 skill Antigravity (Remotion, Voice Studio, Editfortiktok) + skill humanizer trên Gemini.
  - 2 folder đã tạo: "Skill antigravity" (đủ file Editfortiktok đã giải nén) + voice-backup-[tên giọng] (đủ 3 file — hoặc chưa có ref-audio.mp3 với khách mới, sẽ tạo sau khi đăng video đầu tiên).
  - 38 file skill đã tải lên Muse và Muse đọc được.
  - 10 ảnh nhân vật đã nhận đủ, nhân vật nam/nữ.
- Nếu mục kiểm tra nào chưa đạt: ghi rõ **mục nào + lý do + cần khách làm gì** (ví dụ: khách mới chưa có final → chưa có `ref-audio.mp3`, sẽ tạo sau khi đăng video đầu tiên). Không báo cáo "xong" khi chưa đủ.
- Báo cáo tổng kết xong thì setup hoàn tất — chuyển sang chạy pipeline cho khách theo các skill trong bộ plugin.

## 8.5. Cách xác minh xong bước
- Đủ 11/11 mục kiểm tra (mục 8.3).
- Báo cáo tổng kết đã gửi cho khách.

## 8.6. Lỗi thường gặp
| Lỗi | Cách xử lý |
|---|---|
| 1 mục kiểm tra chưa đạt | Sửa/xử lý đúng bước tương ứng rồi kiểm tra lại mục đó. Không bỏ qua mục chưa đạt. |
| Khách mới chưa có video → mục 5 chưa đủ 3 file | Đây là trường hợp đã chốt (bước 06): chưa có `ref-audio.mp3` là đúng, ghi rõ sẽ tạo sau khi đăng video đầu tiên. Mục 5 vẫn tính là đạt với ghi chú này. |
| Báo cáo tổng kết thiếu thông tin | Đối chiếu lại từng mục kiểm tra (mục 8.3) — báo cáo phải có đủ: tài khoản, folder, project, skill, 2 folder, 38 file, 10 ảnh. |

## 8.7. Bước tiếp theo
- Không còn bước setup nào. Setup hoàn tất → chạy pipeline cho khách theo các skill trong bộ plugin (Chọn sản phẩm → Viết kịch bản → Flow → Drive → Antigravity → Final-QC → Đăng bài).

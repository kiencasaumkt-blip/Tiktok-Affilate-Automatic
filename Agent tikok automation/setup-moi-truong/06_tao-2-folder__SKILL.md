---
name: tiktok-setup-06-tao-2-folder
description: Bước 06 setup môi trường — tạo 2 folder CÙNG 1 LÚC sau khi cài xong các skill cho Antigravity: folder "Skill antigravity" (giải nén Editfortiktok.zip vào đây — làm cả 2 việc: vừa gửi zip cho Antigravity cài, vừa giải nén vào folder) + folder voice-backup-[tên giọng] (ref-audio.mp3 + ref-text.txt + profile-info.md; khách mới chưa có video thì chưa cần ref-audio).
---

# BƯỚC 06 — TẠO 2 FOLDER CÙNG 1 LÚC

> **Thời điểm: sau khi cài xong các skill cho Antigravity (bước 04) — làm cả 2 folder cùng 1 lúc.**
> Bước trước: bước 04 — đã cài xong 3 skill Antigravity; bước 02 — đã có tên giọng (tự phân tích từ 10 ảnh nhân vật).
> Bước tiếp theo: bước 07 — Tải 38 file skill lên Muse.

## 6.1. Mục tiêu
- Tạo đủ 2 folder trong folder gốc `"Tiktok Automation"`: folder `"Skill antigravity"` (đủ file Editfortiktok đã giải nén) + folder voice-backup (đủ 3 file, hoặc chưa có ref-audio với khách mới — xem mục 6.4).

## 6.2. Điều kiện đầu vào
- Đã cài xong các skill cho Antigravity (bước 04 xong) — **chưa cài xong thì chưa tạo 2 folder**.
- Đã có tên giọng (bước 02 — agent tự phân tích từ 10 ảnh nhân vật). Chưa có tên giọng thì chưa tạo được folder voice-backup — quay lại bước 02.
- Đã có file Editfortiktok.zip (khách gửi lúc setup).
- Folder gốc `"Tiktok Automation"` đã có (bước 03).

## 6.3. Folder "Skill antigravity"
- Tạo folder **"Skill antigravity"** trong folder gốc "Tiktok Automation" (Drive của tài khoản gói cao nhất).
- **Giải nén Editfortiktok.zip rồi ném toàn bộ file đã giải nén vào folder này.**
- **LÀM CẢ 2 VIỆC** — không bỏ việc nào:
  - (a) Gửi Editfortiktok.zip cho Antigravity cài (đã làm ở bước 04).
  - (b) Giải nén Editfortiktok.zip vào folder "Skill antigravity" (làm ở bước này, cùng lúc với folder voice-backup).
- Xác minh: folder "Skill antigravity" có đủ file Editfortiktok đã giải nén (đối chiếu số file với nội dung file Editfortiktok.zip).

## 6.4. Folder voice-backup
- Tạo folder **voice-backup** trong folder gốc "Tiktok Automation", **cùng lúc** với folder "Skill antigravity" (mục 6.3).
- Tên folder: `voice-backup-[tên giọng]` — trong đó **tên giọng do agent tự phân tích từ 10 ảnh nhân vật khách đã gửi** (bước 02). Không hỏi khách đặt tên giọng, không lấy tên giọng từ khách.
- Tạo folder dựa theo nhân vật (nam/nữ đã xác định từ 10 ảnh).

### Nội dung folder voice-backup (đủ 3 file)
| File | Nội dung |
|---|---|
| `ref-audio.mp3` | Đoạn giọng mẫu sạch **10–30 giây**, không nhạc nền, không tạp âm |
| `ref-text.txt` | Transcript **chính xác từng chữ** của đoạn `ref-audio.mp3` (dùng để kiểm tra giọng sau khi load lại) |
| `profile-info.md` | Tên giọng + profile ID (nếu có) + ngày backup |

### Cách tạo ref-audio.mp3 (như cách đã làm trước đây)
- Cắt một đoạn giọng sạch **10–30 giây** từ một **video final đã đăng** của khách.
- Dùng **file SRT** của video đó làm `ref-text.txt` (transcript chính xác của đoạn đã cắt).
- Ghi `profile-info.md`: tên giọng (agent tự phân tích từ ảnh — bước 02) + profile ID (nếu có) + ngày backup.
- **Vì sao cần folder này:** mỗi conversation Antigravity mới là một máy ảo (VM) mới — giọng clone không có sẵn trên máy mới (chỉ có profile demo), nên mỗi video mới phải load lại giọng từ folder voice-backup này rồi mới dựng video (xem skill Nhân vật + Giọng đọc trong bộ plugin).

### Quy tắc ref-audio cho khách mới (đã chốt)
- Khách mới **chưa có video/final nào thì KHÔNG cần file `ref-audio.mp3`** — bỏ qua phần tạo `ref-audio.mp3` ở bước setup, không hỏi thêm, không tự bịa nguồn mẫu giọng khác.
- **Sau khi đăng video đầu tiên của khách thì mới tạo `ref-audio.mp3`**: cắt đoạn giọng sạch 10–30 giây từ video final đầu tiên đã đăng + dùng SRT làm `ref-text.txt`, rồi bổ sung đủ 3 file vào folder voice-backup.
- Các phần khác của voice-backup (`ref-text.txt`, `profile-info.md`) làm sau khi đã có `ref-audio.mp3`.

## 6.5. Cách xác minh xong bước
- Cả 2 folder đã có trong folder gốc "Tiktok Automation".
- Folder "Skill antigravity" đủ file Editfortiktok đã giải nén.
- Folder voice-backup: khách đã có video thì đủ 3 file (`ref-audio.mp3` + `ref-text.txt` + `profile-info.md`); khách mới chưa có video/final nào thì chưa có `ref-audio.mp3` (tạo sau khi đăng video đầu tiên).

## 6.6. Lỗi thường gặp
| Lỗi | Cách xử lý |
|---|---|
| Tạo 2 folder không cùng lúc (tạo trước 1 folder rồi mới tạo folder còn lại sau) | Không sao nếu cả 2 đều đã tạo xong và đủ nội dung — nhưng đúng quy trình là làm cùng 1 lúc. Kiểm tra lại cả 2 folder đều đủ nội dung rồi mới sang bước 07. |
| Folder voice-backup đặt sai tên giọng | Đổi tên folder theo tên giọng agent đã phân tích từ ảnh (bước 02). Không hỏi khách đặt tên khác. |
| Khách mới chưa có video/final nào | Không tạo `ref-audio.mp3` ở bước này (theo quy tắc mục 6.4). Ghi rõ: sẽ tạo sau khi đăng video đầu tiên. Không hỏi thêm, không tự bịa nguồn mẫu giọng. |
| Giải nén thiếu file trong folder "Skill antigravity" | Đối chiếu lại số file với nội dung file Editfortiktok.zip, giải nén lại phần thiếu. |

## 6.7. Bước tiếp theo
- Bước 07 — Tải 38 file skill lên Muse (`07_tai-38-file-skill__SKILL.md`).

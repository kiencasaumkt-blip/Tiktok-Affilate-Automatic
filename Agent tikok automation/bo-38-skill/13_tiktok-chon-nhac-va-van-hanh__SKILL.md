---
name: tiktok-chon-nhac-va-van-hanh
description: Chọn nhạc + vận hành mượt mà cho kênh TikTok Shop Affiliate — chọn nhạc remix Việt/Trung hot trend hợp mood từng video (cấm phonk/chill/bài Rubik, cấm trùng bài, ưu tiên không lời, âm lượng −10dB làm điểm bắt đầu cân chỉnh theo từng bài, chỉ nhạc có trong thư viện TikTok Studio) + các kỹ năng phụ trợ để agent làm việc trơn tru (chọn trình duyệt, xử lý CAPTCHA, đăng nhập Google/TikTok, kiểm tra session trước, cấp file cho trình duyệt, tải/xác minh file Drive, xử lý trang bị chặn, luân phiên credit Flow, kiểm tra health Voice Studio, lưu trạng thái từng bước, 1 video lỗi không dừng các video khác, khi nào hỏi khách khi nào tự làm). Dùng lúc chọn nhạc cho mỗi video và trong suốt quá trình sản xuất/đăng. Đầu ra: nhạc đã chọn + đã kiểm tra + đã ghi log (không trùng bài trong ngày).
---

# CHỌN NHẠC + VẬN HÀNH MƯỢT MÀ — TikTok Shop Affiliate

> **Skill này có 2 phần:**
> - **Phần A (mục 1): Chọn nhạc** — nhạc là "nhịp tim" của video: nhạc hợp mood thì video cuốn, nhạc sai mood thì video chán dù hình đẹp.
> - **Phần B (mục 2): Kỹ năng phụ trợ (skill râu ria)** — các thao tác nền để agent làm việc trơn tru, không bị kẹt (CAPTCHA, đăng nhập, session, file, trang bị chặn, credit, health check, lưu trạng thái...). Không có phần B thì agent hay bị kẹt giữa chừng.
> Chỉ làm theo workflow mới nhất. Workflow cũ (dùng nhạc phonk, âm lượng −20dB, dùng 1 bài cho nhiều video, tự đăng nhập Google/TikTok, hỏi khách mã xác minh khi session đã có sẵn) đã bị thay thế hoàn toàn — không dùng nữa.
> Skill này KHÔNG chứa bất kỳ thông tin tài khoản nào của khách hàng (không tên tài khoản TikTok, không email Google, không mật khẩu, không voice clone ID/tên, không file nhân vật, không Drive). Các giá trị thuộc về tài khoản được liệt kê ở mục 5 — lấy từ khách hàng lúc setup, không có sẵn trong skill.

---

## 0. Mục đích và vị trí trong workflow

### 0.1. Phần A — Chọn nhạc làm gì
Chọn **1 bài nhạc nền** cho mỗi video: remix Việt/Trung đang hot trend, hợp nội dung/mood của video đó, không lời (hoặc đoạn không lời), âm lượng vừa đủ (nhạc rõ mà giọng đọc vẫn nổi), chỉ dùng nhạc có trong thư viện TikTok Studio.

### 0.2. Phần B — Kỹ năng phụ trợ làm gì
Các thao tác nền để agent làm việc trơn tru trong suốt quá trình sản xuất + đăng: chọn đúng trình duyệt, xử lý CAPTCHA, đăng nhập đúng cách, kiểm tra session trước khi hỏi khách, cấp file đúng cách cho trình duyệt, tải/xác minh file Drive, xử lý trang bị chặn, luân phiên credit, kiểm tra health, lưu trạng thái từng bước để tiếp tục được khi bị gián đoạn.

### 0.3. Khi nào dùng skill này
- **Phần A:** lúc chọn nhạc cho mỗi video (trước khi đăng — xem skill Lưu final / Đăng bài mục chọn nhạc).
- **Phần B:** trong suốt quá trình làm việc (sản xuất, đăng, kiểm tra) — mỗi khi gặp CAPTCHA, đăng nhập, session, file, trang bị chặn, credit, health check.

### 0.4. Đầu vào / đầu ra
| Phần | Đầu vào | Đầu ra |
|---|---|---|
| A — Nhạc | Mood/nội dung/chủ đề của video + danh sách nhạc tham khảo (mục 1.6) + log nhạc đã dùng (mục 1.9) | 1 bài nhạc đã chọn + đã kiểm tra (trong thư viện, không lời/đoạn không lời, không trùng, âm lượng điểm bắt đầu) + đã ghi log |
| B — Vận hành | Tình huống gặp phải (CAPTCHA / đăng nhập / session / file / trang chặn / credit / health) | Cách xử lý đúng (mục 2) — không bị kẹt, không hỏi khách việc đã có cách tự làm |

---

## 1. PHẦN A — CHỌN NHẠC (quy tắc v5)

### 1.1. Nhạc nào được dùng
- **Nhạc REMIX VIỆT hoặc REMIX TRUNG đang HOT TREND** — đang trend trên TikTok/Douyin/YouTube lúc đăng.
- **PHÙ HỢP với nội dung/mood của từng video** — trước khi đăng MỖI video, xem nội dung/góc/mood của video đó rồi chọn 1 bài phù hợp. Không dùng 1 bài cho mọi video.
- **Chỉ dùng nhạc có giấy phép thương mại, tìm TRONG thư viện nhạc TikTok Studio** (xem mục 1.8). Bài nào không có trong thư viện thì bỏ qua, chọn bài khác.
- **Ví dụ chuẩn về phong cách:** bài "âm thanh gốc - Air Remix" — đúng kiểu cần dùng: remix, đang trend, hợp mood video. Lấy bài này làm chuẩn mực khi chọn nhạc (không phải để dùng lại bài này — xem mục 1.9).

### 1.2. Nhạc nào CẤM (không bao giờ dùng)
| Cấm | Lý do |
|---|---|
| **Nhạc phonk** | Đã đăng phonk nhiều, nghe không hay. Dừng hoàn toàn. |
| **Nhạc chill** | Nhạc chill làm video buồn ngủ, không hợp video bán hàng (video bán hàng cần năng lượng). |
| **Bài "Montagem da Chupeta - Lthiago" (bài Rubik)** | CẤM vĩnh viễn — bài này đã bị cấm dùng. |
| **Dùng cùng 1 bài cho nhiều video** | Mỗi video 1 bài khác nhau (xem mục 1.9 — ghi log để không trùng). |
| **Nhạc không có giấy phép / nhạc ngoài thư viện** | Chỉ dùng nhạc trong thư viện TikTok Studio. Không tự tải nhạc ngoài về gắn vào video. |
| **Nhạc có lời át giọng đọc** | Nếu bài có lời thì chỉ dùng ĐOẠN KHÔNG LỜI (xem mục 1.3). |

- **Script `scripts/check-music.py`** kiểm tra bài nhạc đã chọn có vi phạm danh sách cấm không (xem mục 4).
- **Các bài phonk đã cấm cụ thể (không dùng):** QUANTUM 2.0, AURA, NO FEAR!, Trollge Phonk Sped Up, Dixie, GTA - PHONKA TRUCK — các bài này nằm trong danh sách cấm của script kiểm tra (mục 4.1); kể cả biến thể tên bài (ví dụ: "AURA — Ogryzek", "QUANTUM 2.0 (Sped Up)") cũng CẤM.

### 1.3. Ưu tiên KHÔNG LỜI (không lời / instrumental / KO VOCAL)
- **Ưu tiên nhạc KHÔNG LỜI** (instrumental / KO VOCAL) để giọng đọc của video rõ.
- Nếu bài có lời thì **chọn ĐOẠN KHÔNG LỜI của bài đó** — đoạn có lời dễ lẫn vào giọng đọc của video, nghe bị rối.
- **Nghe thử ~5 giây trước khi chốt:** beat hợp mood, không át giọng đọc.
- **Cách tìm bản không lời trong thư viện:** gõ tên bài + "instrumental" / "KO VOCAL" / "không lời" vào ô tìm nhạc trong TikTok Studio. Nếu có bản không lời thì dùng bản đó; nếu không có thì dùng đoạn không lời của bản có lời.

### 1.4. Âm lượng — −10dB làm điểm bắt đầu, cân chỉnh theo từng bài
- **Âm lượng khoảng −10dB (~25–30%) làm điểm bắt đầu** (mức cũ −20dB / ~5–10% là quá nhỏ, nhạc nghe không rõ).
- **CÂN CHỈNH THEO TỪNG BÀI** — mỗi bài nhạc có âm lượng gốc khác nhau, nên chỉnh sao cho **nhạc nghe rõ mà giọng đọc vẫn nổi trên nhạc**. Không áp một mức cố định cho mọi bài.
- **Cách cân chỉnh:**
  1. Đặt −10dB (~25–30%) làm điểm bắt đầu.
  2. Nghe thử: nhạc có rõ không? Giọng đọc có nổi không?
  3. Nhạc quá nhỏ (không nghe rõ beat) → tăng âm lượng (lên −8dB / ~35%).
  4. Nhạc át giọng đọc (nghe không rõ lời) → giảm âm lượng (xuống −12dB / ~20%).
  5. Chốt mức cuối cùng khi **nhạc rõ + giọng đọc nổi** cùng lúc.
- **Dải khuyến nghị:** −15dB đến −5dB (~15–40%). **Ngoài dải này thì WARNING (cảnh báo), không FAIL** — nghe thử lại: nhạc quá nhỏ (không nghe rõ beat) thì tăng âm lượng; nhạc át giọng đọc thì giảm. Nếu nghe thử thấy nhạc rõ + giọng đọc nổi thì vẫn dùng được dù âm lượng ngoài dải khuyến nghị.

### 1.5. Cách tìm nhạc hot trend (cập nhật danh sách thường xuyên)
- **Nguồn tìm nhạc hot trend:**
  1. **TikTok Creative Center** (trending sounds) — xem bài nào đang trend trên TikTok lúc đó.
  2. **Trang "Khám phá" / "Âm thanh đang thịnh hành" trong TikTok Studio** — xem bài nào đang được dùng nhiều.
  3. **Douyin music chart** (cho nhạc Trung) — xem bài nào đang hot trên Douyin.
  4. **YouTube / BXH remix TikTok** (cho nhạc Việt) — xem bài remix nào đang được nghe nhiều.
- **Cập nhật danh sách nhạc tham khảo (mục 1.6) mỗi tuần** — nhạc hot trend thay đổi nhanh (bài hot tuần này có thể hết hot tuần sau). Danh sách cũ quá 2 tuần thì kiểm tra lại trend trước khi dùng.
- **Không dùng bài đã hết trend** — bài hết trend thì video kém viral (người xem đã nghe chán bài đó).

### 1.6. Danh sách nhạc tham khảo (tìm trong thư viện TikTok Studio — bài nào không có thì bỏ qua)
> Danh sách này nghiên cứu ngày 07/12/2026. Khi đăng, tìm tên bài TRONG THƯ VIỆN NHẠC TikTok Studio — bài nào không có trong thư viện thì bỏ qua, chọn bài khác trong danh sách hoặc bài remix Việt/Trung khác đang trend trong thư viện, hợp mood video. Không tự tải nhạc ngoài về gắn vào video.

**Remix Việt hot trend:**
- Thành Đô (remix) — beat vừa phải, hợp nhiều mood
- Thanh Xuân Không Đợi (remix) — beat vui, hợp video nhà cửa / dọn nhà
- Thương Nhau Đến Thế (remix)
- Sóng Gió (remix) — beat mạnh, hợp video Gen Z / vui nhộn
- Nụ Cười Của Em (remix) — vui, hợp video Gen Z
- Anh Vội Quên (remix), Lo Người Ướt Áo (remix), Ngày Mình Chia Tay (remix), Em Thua Cô Ta (remix), Tránh Duyên (remix), Cô Thắm Không Về (remix), Sao Băng (remix)
- Hồi Chiều Trời Mưa x Trả Cho Anh x Mưa Rơi Vào Phòng (KO VOCAL) — bản không lời, hợp video cần giọng rõ
- Mashup 10IN1 Lộn Xộn / Mashup 10in1 DC Tâm — mashup nhiều bài, beat dồn dập

**Remix Trung hot trend (Douyin / TikTok):**
- 绿野仙踪 — sáo trúc KHÔNG LỜI, hợp cảnh nhà cửa / ấm cúng
- 弥渡山歌 — remix điện tử dân ca, beat vui, hợp video Gen Z / vui nhộn
- 热爱105°C的你 (Super Idol) — vui nhộn, hợp Gen Z
- 如果我一颗心被你俘虏, 你的不经意, 大展鸿图 — rap mẫu opera, năng lượng cao
- 咏春 (氛围版) — atmospheric, chậm, hợp video mood nhẹ / ấm cúng
- Mi Yang Yang Kelengkeng Remix — folk remix, hợp video vui / Gen Z
- DJ Mandarin / Manyao remix — các bản DJ mix nhạc Hoa (nhiều bài, tìm trong thư viện theo tên)

**Video Noel / lễ:** nhạc Giáng sinh remix đang trend trong thư viện (ví dụ kiểu "Sleigh Ride (Trap Remix)").

### 1.7. Gợi ý theo mood video (chọn 1 bài, không trùng các video khác trong ngày)
| Mood video | Gợi ý nhạc |
|---|---|
| Video vui / Gen Z | 弥渡山歌, Super Idol, Sóng Gió remix, Nụ Cười Của Em remix |
| Video nhà cửa ấm cúng | 绿野仙踪 (không lời), Thành Đô remix, Thanh Xuân Không Đợi remix |
| Video Noel / lễ | Nhạc Giáng sinh remix đang trend |
| Video dọn nhà / Tết | Thành Đô remix, Tránh Duyên remix |
| Video cần giọng đọc thật rõ | Ưu tiên bản KHÔNG LỜI — 绿野仙踪, hoặc bản KO VOCAL của bài Việt |
| Video Event (theo mùa/lễ) | Nhạc theo chủ đề Event đó (Noel → Giáng sinh remix; Tết → nhạc Tết remix) |

### 1.8. Nhạc phải có trong thư viện TikTok Studio — cách kiểm tra
1. Mở **thư viện nhạc** trong TikTok Studio (lúc đăng video).
2. Gõ tên bài vào ô tìm nhạc.
3. **Tìm thấy bài** → dùng được (kiểm tra tiếp: có bản không lời không? Nghe thử ~5 giây?).
4. **Không tìm thấy bài** → bỏ qua, chọn bài khác trong danh sách (mục 1.6) hoặc bài remix Việt/Trung khác đang trend trong thư viện.
5. **Không tự tải nhạc ngoài về gắn vào video** — nhạc ngoài thư viện không có giấy phép, video có thể bị gỡ / mất tiếng.

### 1.9. Ghi log nhạc đã dùng — không trùng bài
- **Ghi tên bài đã dùng vào log nhạc** sau mỗi video đăng (xem mục 4 — script `scripts/log-music.py`).
- **Không dùng lại cùng 1 bài cho video khác trong cùng ngày** (10 video/ngày = 10 bài khác nhau). **Trùng bài trong ngày = FAIL** (script `check-music.py` chặn).
- **Bài đã dùng 1–7 ngày trước: NOTE (ghi chú, không chặn)** — vẫn ưu tiên bài mới, nhưng dùng lại được nếu không có bài khác hợp mood. Script `check-music.py` chỉ ghi chú, không FAIL.
- **Log nhạc gồm:** ngày, slot, tên bài, nghệ sĩ (nếu có), âm lượng (dB), không lời / đoạn không lời, mood video.
- **Trước khi chọn nhạc cho video mới:** đọc log nhạc 7 ngày gần nhất + log hôm nay → loại bài đã dùng trong ngày; bài đã dùng 1–7 ngày trước thì ghi chú, ưu tiên chọn bài chưa dùng.

### 1.10. Quy trình chọn nhạc cho 1 video (từng bước)
1. **Đọc mood/nội dung/chủ đề của video** (xem kịch bản + xem final).
2. **Mở log nhạc 7 ngày gần nhất** (`--list --days 7` — 7 ngày trước hôm nay) **+ log hôm nay** (`--list --date <hôm nay>`) → loại bài đã dùng trong ngày (bài dùng 1–7 ngày trước chỉ ghi chú).
3. **Chọn 2–3 bài ứng viên** từ danh sách tham khảo (mục 1.6) hoặc từ trend mới, hợp mood video.
4. **Kiểm tra từng bài trong thư viện TikTok Studio** (mục 1.8) — bài nào không có trong thư viện thì bỏ.
5. **Ưu tiên bản không lời / KO VOCAL** (mục 1.3) — nếu có bản không lời thì dùng bản đó.
6. **Nghe thử ~5 giây** từng bài ứng viên: beat hợp mood, không át giọng đọc.
7. **Chốt 1 bài** → kiểm tra bằng script `scripts/check-music.py` (không vi phạm danh sách cấm, không trùng bài trong ngày, âm lượng trong dải khuyến nghị — ngoài dải thì cảnh báo, không chặn).
8. **Đặt âm lượng −10dB (~25–30%) làm điểm bắt đầu**, cân chỉnh theo từng bài (mục 1.4).
9. **Ghi log nhạc** bằng script `scripts/log-music.py` (ngày, slot, tên bài, âm lượng, không lời/đoạn không lời, mood).
10. **Kiểm tra sau khi đăng:** mở video đã đăng, nghe nhạc có rõ không, giọng đọc có nổi không. Nếu nhạc quá nhỏ/to thì ghi chú vào log (để lần sau cân chỉnh tốt hơn).

---

## 2. PHẦN B — KỸ NĂNG PHỤ TRỢ (skill râu ria) — để agent làm việc mượt mà

### 2.1. Chọn đúng trình duyệt
| Công việc | Trình duyệt dùng | Ghi chú |
|---|---|---|
| Antigravity, Flow, TikTok Studio, Drive | **Trình duyệt cloud** (web máy tính) | Ưu tiên cloud 1 (có session Google + TikTok). Cloud 2 chỉ dùng khi cloud 1 không có session. |
| TikTok Studio | **Không dùng trình duyệt trên điện thoại** | Trình duyệt điện thoại chưa đăng nhập TikTok, gặp CAPTCHA, không đăng được. |
| Kiểm tra nhanh (đọc trang web) | Trình duyệt cloud hoặc đọc văn bản trang web | Đọc văn bản trang web không cần đăng nhập (chỉ đọc được nội dung công khai). |

- **2 trình duyệt cloud:** cloud 1 và cloud 2 (máy chủ). Mỗi trình duyệt có session riêng — session Google/TikTok ở cloud 1 không có ở cloud 2.
- **Trình duyệt trên điện thoại (in-app):** dừng khi đóng app. Không dùng cho công việc cần session TikTok/Google.

### 2.2. Xử lý CAPTCHA (xác minh captcha)
- **Trình duyệt thường tự vượt qua được CAPTCHA** (với đủ nỗ lực) — để trình duyệt tự xử lý trước.
- **Khi trình duyệt đang xử lý CAPTCHA:** bảo trình duyệt tiếp tục tự xử lý. Chỉ hỏi khách khi đã thử mọi cách mà trình duyệt vẫn không qua được.
- **Khi trình duyệt báo không qua được CAPTCHA:** báo khách, đề nghị khách **tự giải CAPTCHA bằng trình duyệt live** (khách cầm trình duyệt, giải CAPTCHA, rồi trả lại cho agent tiếp tục từ chỗ dừng). Nhiệm vụ tiếp tục từ chỗ dừng sau khi khách trả lại.
- **Không đề nghị khách giải CAPTCHA cho:** công việc chạy theo lịch (scheduled run), công việc tự động chạy nền (proactive), công việc do web artifact khởi động — các công việc này không có khách ở đó để giải.
- **Khi trang web từ chối agent AI:** báo khách là trang đó không cho phép Muse, dùng phương án thay thế (nếu có), hoặc đề nghị khách tự làm bằng trình duyệt live.
- **Giải CAPTCHA chỉ phê duyệt bước đó** — không phê duyệt đăng nhập, mua hàng, hay bước nào khác.

### 2.3. Đăng nhập Google — chỉ dùng Authenticator (2FA) qua 2fa.live
- **Google xác minh: CHỈ dùng Authenticator (TOTP) qua 2fa.live** — "Try another way" → Google Authenticator → nhập 2FA secret vào 2fa.live → lấy mã 6 số.
- **KHÔNG BAO GIỜ dùng:** tap-Yes trên điện thoại, mã qua email, mã qua SMS.
- **KHÔNG BAO GIỜ đăng nhập mới Google trên trình duyệt không có session** — đăng nhập mới tự động ping điện thoại khách (gây phiền + rủi ro khóa).
- **Chuyển tài khoản: chỉ dùng switch-account, không bao giờ sign out** — sign out làm mất session, phải đăng nhập lại (rủi ro ping điện thoại).
- **Trước khi đăng nhập:** kiểm tra session đã có sẵn chưa (mục 2.5). Nếu session đã có thì dùng luôn, không đăng nhập lại.

### 2.4. Đăng nhập TikTok — khách tự làm qua takeover
- **Đăng nhập TikTok do khách tự làm** qua trình duyệt (takeover) — agent tự đăng nhập có thể kích hoạt xác minh / khóa tài khoản.
- **Không dùng trình duyệt trên điện thoại** cho TikTok Studio (chưa đăng nhập, gặp CAPTCHA).
- **Sau khi khách đăng nhập xong:** kiểm tra session TikTok còn hoạt động không (mở TikTok Studio xem có vào được không) trước khi đăng video.

### 2.5. Kiểm tra session trước — không hỏi khách mã khi session đã có sẵn
- **Trước khi hỏi khách mã xác minh / đăng nhập:** kiểm tra xem session đã có sẵn chưa (mở trang cần làm, xem có vào được không).
- **Nếu session đã có sẵn thì dùng luôn** — không hỏi khách mã, không đăng nhập lại.
- **Chỉ hỏi khách mã khi:** session hết hạn / không có session, và công việc bắt buộc phải đăng nhập.
- **Khi hỏi khách mã:** ghi rõ mã của tài khoản nào, dùng cho trang nào, bước nào (để khách không gửi nhầm mã của tài khoản khác).
- **Mật khẩu / mã khách gửi trong chat:** không dùng lại, không lưu trữ, không ghi vào file/skill.

### 2.6. Cấp file cho trình duyệt (file grant) — quy tắc bắt buộc
- **Một browser task CHỈ upload được file đã được cấp rõ ràng qua tham số `files`.**
- File mà task tự tải về (ví dụ tải từ Drive) sẽ **bị từ chối** khi upload lại lên TikTok Studio / Google Drive ("not a file granted for this task").
- **Vì vậy:** trước khi giao task upload file, phải có **bản sao local** của file đó (đã kiểm tra đúng kích thước + SHA256) và **cấp file đó qua tham số `files`** cho browser task.
- **Không bao giờ giả định** task có thể upload lại file nó tự tải — luôn cấp file local trước.

### 2.7. Tải file từ Drive — cách tải đúng (file hay không flush xuống đĩa)
- **Vấn đề:** tải file từ Drive bằng trình duyệt thường không flush xuống đĩa (file tải về không có trên máy / 0 byte).
- **Cách tải đúng (đã chứng minh):** mở **preview file trong tab mới hoàn toàn** rồi bấm "Tải xuống" (Download).
- **Sau khi tải:** kiểm tra file trên đĩa — đúng kích thước byte? Đúng SHA256? ffprobe đọc được không? (xem skill Làm Drive mục 6).
- **File tải lỗi (sai kích thước / sai SHA256 / 0 byte):** tải lại; không dùng file lỗi.

### 2.8. Xử lý trang bị chặn (blocked / 403)
- **Trang sản phẩm (PDP) TikTok thường bị chặn ở cấp server** ("Request blocked due to unusual activity") — không dựa vào PDP web để kiểm tra sản phẩm. Dùng nguồn khác (TikTok Studio product picker, app TikTok).
- **Mở link video TikTok trực tiếp trong tab mới đôi khi trả về HTTP 403** — cách làm: vào **trang cá nhân của kênh** rồi điều hướng nội bộ đến video đó.
- **Đọc văn bản trang web công khai có thể đọc được** trang video TikTok (tác giả, mô tả, nhạc, thời lượng, số lượt xem) — dùng để xác minh bài đăng tồn tại.
- **Trang web chặn agent AI:** báo khách, dùng phương án thay thế (nếu có), hoặc đề nghị khách tự làm bằng trình duyệt live.

### 2.9. Luân phiên credit Flow (2 tài khoản Ultra)
- **Credit Flow: luân phiên đều giữa 2 tài khoản Ultra** (khi cả 2 đều có session) — không dùng 1 tài khoản cho mọi video (hết credit nhanh).
- **Quy tắc luân phiên này CHỈ áp cho Flow** — Antigravity dùng đúng **1 tài khoản** (không luân phiên), xem mục 5.
- **Kiểm tra credit trước khi sản xuất:** mở Flow xem credit còn bao nhiêu ở mỗi tài khoản → chọn tài khoản có credit nhiều hơn / luân phiên đều.
- **Nếu 1 tài khoản bị đăng xuất trên Flow:** chỉ dùng tài khoản còn lại; không tự đăng nhập lại trên trình duyệt không có session (rủi ro ping điện thoại khách).

### 2.10. Kiểm tra health Voice Studio (trước khi dựng)
- Trong conversation Antigravity mới, **cài Voice Studio TRƯỚC TIÊN** (trước khi gửi lệnh dựng).
- **Kiểm tra health:** GET `http://localhost:3900/health` phải trả về `status: "ok"`, và GET `http://localhost:3900/setup/status` phải có `models_ready: true`.
- **Chỉ khi health OK mới dựng.** Không dựng khi Voice Studio chưa sẵn sàng.
- Nếu health FAIL: cài/khởi động lại Voice Studio TRONG conversation đó rồi kiểm tra lại; không mở conversation mới để fix.

### 2.11. Lưu trạng thái từng bước — để tiếp tục được khi bị gián đoạn
- **Lưu trạng thái sau mỗi bước** (chọn sản phẩm → viết kịch bản → Flow → Drive → Antigravity → QC → đăng → thông báo) — để khi bị gián đoạn (mất điện, VM thay thế, trình duyệt đóng) thì tiếp tục được từ bước dừng, không làm lại từ đầu.
- **Lưu ở đâu:** file trạng thái trong folder ngày / folder slot (ví dụ: run-log, manifest, phiếu QC) — không lưu trạng thái trong bộ nhớ chat (chat bị compact thì mất).
- **Sau khi bị gián đoạn:** đọc file trạng thái → biết đang ở bước nào → tiếp tục từ bước đó (không làm lại bước đã xong).
- **Một video lỗi không dừng các video khác** — các video độc lập; video nào lỗi thì xử lý riêng, các video khác tiếp tục.

### 2.12. Khi nào hỏi khách, khi nào tự làm (quy tắc tự chủ)
- **Tự làm (không hỏi khách):** các bước đã được khách phê duyệt đứng (standing approval) — ví dụ: hoa hồng tối thiểu 5%, quy tắc giọng đọc, phê duyệt đăng bài, nhạc, AI label, chọn sản phẩm theo hard filter, xử lý lỗi kỹ thuật (thử lại, đổi ảnh neo, nạp lại giọng từ backup).
- **Hỏi khách khi:** cần quyết định của khách (thêm sản phẩm vào Showcase, chọn sản phẩm khi không có sản phẩm đủ chuẩn, đăng hay bỏ video lỗi, đổi quy tắc), cần khách làm việc chỉ khách làm được (đăng nhập TikTok, giải CAPTCHA, thêm sản phẩm vào Showcase bằng app, bấm xác minh), hoặc khi không xác minh được tính tuân thủ (không đăng khi không chắc chắn).
- **Khi hỏi khách:** hỏi 1 câu rõ ràng, kèm theo phương án đề xuất + chi phí/rủi ro của từng phương án (để khách quyết nhanh, không phải hỏi lại).
- **Khi khách nói "dừng":** dừng ngay lập tức, báo cáo đúng chỗ đang dừng (đang ở bước nào, video nào xong/chưa xong).

### 2.13. Xử lý lỗi — thử lại trước khi báo lỗi
- **Lỗi upload "Something went wrong" lần đầu:** tải lại trang (Retry) và upload lại. Không vội báo lỗi cho khách ngay sau 1 lần lỗi.
- **Lỗi tải file / lỗi mạng lần đầu:** thử lại 1 lần. Lỗi nhiều lần mới báo khách.
- **Lỗi do file sai (kích thước / SHA256 / định dạng):** kiểm tra lại file trước khi thử lại (thử lại với file sai thì vẫn lỗi).
- **Khi báo lỗi cho khách:** ghi rõ video nào (slot + ngày + sản phẩm), lỗi gì, đã thử gì (thử mấy lần, thử cách nào), cần khách làm gì. Không báo lỗi chung chung ("video lỗi", "không đăng được").
- **Báo video không fix được sau 2 lượt** — ghi rõ đã fix 2 lượt, lỗi còn lại, không đăng.

---

## 3. Lỗi thường gặp + cách xử lý

### 3.1. Lỗi chọn nhạc
| Lỗi | Dấu hiệu | Xử lý |
|---|---|---|
| **Chọn nhầm nhạc phonk / chill** | Tên bài hoặc thể loại có "phonk" / "chill" | Đổi bài ngay (kiểm tra bằng script `check-music.py` trước khi chốt). |
| **Chọn nhầm bài Rubik** | Tên bài "Montagem da Chupeta - Lthiago" | CẤM vĩnh viễn — đổi bài ngay. |
| **Trùng bài đã dùng trong ngày** | Tên bài có trong log nhạc hôm nay | Đổi bài khác (đọc log trước khi chọn — mục 1.9). |
| **Bài không có trong thư viện Studio** | Tìm tên bài trong thư viện không thấy | Bỏ qua, chọn bài khác trong danh sách (mục 1.6) hoặc bài remix khác đang trend trong thư viện. |
| **Nhạc át giọng đọc** | Nghe thử thấy nhạc to hơn giọng | Giảm âm lượng (xuống −12dB / ~20%) hoặc chọn đoạn không lời. |
| **Nhạc quá nhỏ (không nghe rõ)** | Nghe thử thấy nhạc gần như không có | Tăng âm lượng (lên −8dB / ~35%). |
| **Bài có lời lẫn vào giọng đọc** | Nghe thấy lời bài hát xen vào giọng đọc | Dùng bản không lời / KO VOCAL, hoặc chọn đoạn không lời của bài đó. |
| **Danh sách nhạc cũ (hết trend)** | Bài trong danh sách đã hết hot (2 tuần không cập nhật) | Cập nhật danh sách từ nguồn trend mới (mục 1.5). |

### 3.2. Lỗi vận hành (phần B)
| Lỗi | Dấu hiệu | Xử lý |
|---|---|---|
| **CAPTCHA chặn** | Trình duyệt báo CAPTCHA | Để trình duyệt tự xử lý → không qua được thì đề nghị khách giải bằng trình duyệt live (mục 2.2). |
| **Session Google hết hạn** | Mở Google/Drive/Flow báo cần đăng nhập | Không tự đăng nhập mới (rủi ro ping điện thoại). Báo khách; khách tự đăng nhập qua takeover hoặc dùng tài khoản còn session. |
| **Session TikTok hết hạn** | Mở TikTok Studio báo cần đăng nhập | Báo khách tự đăng nhập qua takeover (mục 2.4). |
| **Upload bị từ chối (file không được cấp)** | Studio/Drive báo file không được cấp | Cấp file local qua `files` rồi upload lại (mục 2.6). |
| **File tải từ Drive 0 byte / sai SHA256** | File trên đĩa không đúng kích thước/SHA256 | Tải lại bằng cách mở preview trong tab mới rồi bấm "Tải xuống" (mục 2.7). |
| **PDP bị chặn** | Mở PDP báo "Request blocked" | Dùng TikTok Studio product picker / app TikTok thay vì PDP web (mục 2.8). |
| **Mở link video trả về 403** | Tab mới báo HTTP 403 | Vào trang cá nhân kênh rồi điều hướng nội bộ đến video (mục 2.8). |
| **Voice Studio health FAIL** | GET /health không trả về "ok" | Cài/khởi động lại Voice Studio TRONG conversation đó (mục 2.10). |
| **Credit Flow hết ở 1 tài khoản** | Flow báo hết credit | Đổi sang tài khoản còn credit (mục 2.9). |
| **Bị gián đoạn giữa chừng** | VM thay thế / trình duyệt đóng / mất điện | Đọc file trạng thái → tiếp tục từ bước dừng (mục 2.11). |

---

## 4. Script kèm theo

### 4.1. `scripts/check-music.py` — Kiểm tra bài nhạc đã chọn (trước khi chốt)
- **Dùng để:** kiểm tra bài nhạc đã chọn có vi phạm quy tắc nhạc v5 không, trước khi chốt nhạc cho video.
- **Kiểm tra:** tên bài/thể loại có chứa từ cấm không (phonk, chill, "Montagem da Chupeta", "Lthiago", các bài phonk đã biết — so khớp theo cụm từ, kể cả biến thể tên bài); âm lượng trong dải khuyến nghị không (−15dB đến −5dB, hoặc 15–40% nếu nhập theo % — ngoài dải thì CẢNH BÁO, không FAIL); bài có trùng với log nhạc trong ngày không (đọc log nhạc — xem mục 4.2 — trùng trong ngày = FAIL); bài có trùng với log nhạc 7 ngày gần nhất không (NOTE, không FAIL); bài có lời không (nếu có lời mà không ghi "đoạn không lời" / "bản không lời" thì cảnh báo).
- **Cách dùng:** `python3 check-music.py --track "Thành Đô" --artist "remix" --volume-db -10 --log nhac-log.jsonl --date 2026-12-08 [--lyrics] [--no-lyrics-segment]`
- **Kết quả:** PASS / FAIL + CẢNH BÁO + liệt kê từng lỗi (từ cấm nào, âm lượng nào sai, trùng bài nào). FAIL (từ cấm / trùng bài trong ngày) thì đổi bài trước khi chốt. CẢNH BÁO (âm lượng ngoài dải khuyến nghị / trùng bài 7 ngày / có lời) thì xem xét đổi bài hoặc dùng đoạn không lời.
- **Tham số:**
  - `--track` (bắt buộc): tên bài nhạc.
  - `--artist` (tùy chọn): nghệ sĩ / bản remix.
  - `--volume-db` (tùy chọn, mặc định −10): âm lượng theo dB (âm, ví dụ −10).
  - `--volume-pct` (tùy chọn): âm lượng theo % (ví dụ 25) — dùng thay cho `--volume-db` nếu nhập theo %.
  - `--log` (tùy chọn): đường dẫn file log nhạc (JSONL — xem mục 4.2). Nếu không có log thì bỏ qua kiểm tra trùng bài (cảnh báo).
  - `--date` (tùy chọn, mặc định hôm nay): ngày đăng (YYYY-MM-DD) — để kiểm tra trùng bài trong ngày.
  - `--lyrics`: bài có lời (mặc định: không lời).
  - `--no-lyrics-segment`: dùng đoạn không lời của bài có lời (chỉ có ý nghĩa khi có `--lyrics`).

### 4.2. `scripts/log-music.py` — Ghi log nhạc đã dùng + xem log
- **Dùng để:** ghi bài nhạc đã dùng vào log (sau mỗi video đăng) và xem log nhạc đã dùng (trước khi chọn nhạc cho video mới).
- **Ghi log:** `python3 log-music.py --log nhac-log.jsonl --date 2026-12-08 --slot 20h30 --track "Thành Đô" --artist "remix" --volume-db -10 [--lyrics | --no-lyrics-segment] --mood "nhà cửa ấm cúng"`
  - Ghi 1 dòng JSON vào file log (tạo file nếu chưa có).
  - Mỗi dòng log gồm: date, slot, track, artist, volume_db, lyrics ("no-lyrics" / "lyrics-segment" / "lyrics"), mood.
- **Xem log:** `python3 log-music.py --log nhac-log.jsonl --list --date 2026-12-08` (liệt kê bài đã dùng trong ngày đó) hoặc `python3 log-music.py --log nhac-log.jsonl --list --days 7` (liệt kê bài đã dùng trong 7 ngày trước hôm nay — đúng 7 ngày, không tính hôm nay; log hôm nay xem bằng `--list --date <ngày>`).
- **Kết quả:** in danh sách bài đã dùng (ngày, slot, tên bài, âm lượng, mood) — để loại bài đã dùng khi chọn nhạc mới.

### 4.3. Quy tắc dùng script
- Script là **công cụ hỗ trợ kiểm tra kỹ thuật**, không thay thế kiểm tra bằng tai (nghe thử nhạc ~5 giây, nghe nhạc có át giọng đọc không — phải làm bằng tai).
- Chạy `check-music.py` cho **mọi bài nhạc** trước khi chốt — không chốt bài chưa kiểm tra.
- Chạy `log-music.py` **sau mỗi video đăng** — không đăng video mà không ghi log nhạc (sẽ trùng bài ngày hôm sau).
- Nếu script báo PASS nhưng nghe thử thấy nhạc không hợp mood / át giọng đọc thì **kiểm tra bằng tai thắng** — đổi bài / chỉnh âm lượng.

---

## 5. Cần lấy từ khách hàng lúc setup (không có sẵn trong skill)

Skill này không chứa thông tin tài khoản. Khi setup cho khách hàng mới, lấy các thông tin sau từ khách hàng (chỉ lấy, không ghi sẵn giá trị thật vào skill):

| Thông tin cần lấy | Dùng để làm gì |
|---|---|
| Kênh TikTok (tên kênh) | Đăng video, chọn nhạc trong thư viện Studio của kênh đó |
| Tài khoản Google có gói Ultra | Làm Flow, Antigravity, Gemini, Drive. **Antigravity dùng đúng 1 tài khoản** (cùng tài khoản với Drive — không luân phiên như Flow); **Flow luân phiên đều 2 tài khoản Ultra** để chia credit (mục 2.9). |
| Quy tắc nhạc riêng của khách hàng (nếu có) | Ví dụ: khách thích thể loại khác (không phải remix Việt/Trung), khách có danh sách nhạc riêng, khách muốn âm lượng khác −10dB — ghi đè lên quy tắc mặc định trong skill và ghi rõ đã ghi đè |
| Quy tắc vận hành riêng của khách hàng (nếu có) | Ví dụ: khách tự đăng nhập TikTok bằng cách khác, khách có trình duyệt riêng — ghi đè lên quy tắc mặc định trong skill và ghi rõ đã ghi đè |

**Bảo mật:** không ghi mật khẩu, mã xác minh, hay thông tin đăng nhập vào skill hay bất kỳ file nào của bộ skill. Thông tin đăng nhập chỉ dùng lúc setup qua kênh bảo mật riêng, không lưu trong skill.

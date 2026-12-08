# BỘ SKILL SETUP MÔI TRƯỜNG — TikTok Automation

> Bộ này **thay thế** file `15_tiktok-setup-moi-truong__SKILL.md` (skill setup dạng 1 file). Nội dung giữ nguyên toàn bộ chi tiết đã chốt trong file 15, chỉ tách thành từng bước riêng để Muse đọc và làm theo đúng thứ tự.
> Dùng **MỘT LẦN duy nhất** khi bắt đầu làm việc với một khách hàng mới.

## Cách dùng bộ skill này (Muse đọc trước khi làm)

1. **Đọc README này trước**, nắm thứ tự các bước.
2. **Làm từng bước theo đúng thứ tự** 00 → 08, mỗi bước là 1 file skill riêng.
3. **Xác minh xong bước này mới sang bước sau.** Bước nào chưa đạt thì sửa/xử lý rồi kiểm tra lại — **không bỏ bước, không nhảy bước**.
4. Mỗi skill ghi rõ: mục tiêu, điều kiện đầu vào (bước trước phải xong), các bước làm, cách xác minh, lỗi thường gặp, bước tiếp theo.
5. **Không tự ý thêm bước nào** ngoài các bước trong bộ này.
6. **Không có bước nền, không đăng nhập Muse.**

## Bảng thứ tự các bước

| Bước | File skill | Mục tiêu | Đầu vào | Đầu ra | Bước tiếp theo |
|---|---|---|---|---|---|
| 00 | `00_xin-thong-tin-khach__SKILL.md` | Xin đủ thông tin đăng nhập từ khách | Khách mới bắt đầu setup | Tài khoản TikTok + tài khoản Google + secret key 2FA | 01 |
| 01 | `01_dang-nhap-tiktok-google__SKILL.md` | Đăng nhập đúng tài khoản TikTok + Google | Thông tin từ bước 00 | TikTok + Google đã đăng nhập đúng | 02 |
| 02 | `02_xin-anh-nhan-vat__SKILL.md` | Thu thập + phân tích 10 ảnh nhân vật | Đã đăng nhập xong (bước 01) | Đủ 10 ảnh + giới tính + tên giọng | 03 |
| 03 | `03_kiem-tra-goi-tao-drive__SKILL.md` | Chọn tài khoản gói cao nhất + tạo folder gốc Drive + lưu ảnh | Đã đăng nhập Google (01) + đã có 10 ảnh (02) | Tài khoản gói cao nhất + folder "Tiktok Automation" + folder "nhan-vat" có 10 ảnh | 04 |
| 04 | `04_setup-antigravity__SKILL.md` | Project + 1 conversation + 3 skill Antigravity | Tài khoản gói cao nhất + folder gốc (03) | Project "Tiktok Automation" + 3 skill đã cài | 05 |
| 05 | `05_cai-humanizer-gemini__SKILL.md` | Cài skill humanizer vào Gemini | Tài khoản Google đã đăng nhập (01) | Gemini có skill humanizer | 06 |
| 06 | `06_tao-2-folder__SKILL.md` | Tạo 2 folder cùng 1 lúc | Skill Antigravity đã cài (04) + tên giọng (02) | Folder "Skill antigravity" + folder voice-backup | 07 |
| 07 | `07_tai-38-file-skill__SKILL.md` | Tải 38 file plugin lên Muse | 38 file trong folder `../bo-38-skill/` | Muse đọc được toàn bộ 38 file | 08 |
| 08 | `08_kiem-tra-cuoi-bao-cao__SKILL.md` | Kiểm tra cuối 11 mục + báo cáo tổng kết | Tất cả các bước 00–07 đã xong | Báo cáo tổng kết, setup hoàn tất | Chạy pipeline |

## Vì sao thứ tự này là bắt buộc (logic của bộ skill)

- **00 trước 01:** chưa xin được tài khoản thì không có gì để đăng nhập. Thiếu tài khoản TikTok hoặc tài khoản Google thì hỏi lại cho đủ rồi mới đăng nhập.
- **01 trước 02:** 10 ảnh nhân vật xin **ngay sau khi đăng nhập xong** tất cả các tài khoản (thứ tự đã chốt). Xin ảnh trước khi đăng nhập thì chưa đúng thời điểm; xin muộn hơn thì làm chậm các bước cần nhân vật.
- **02 trước 03 (phần lưu ảnh):** ảnh nhân vật chỉ **lưu lên Drive ở bước 03**, sau khi đã có folder gốc. Bước 02 chỉ thu thập + phân tích, chưa lưu lên Drive. Ngược lại: nếu chưa đủ 10 ảnh, các bước **không cần nhân vật** vẫn làm tiếp bình thường — chỉ các bước cần nhân vật (tạo folder voice-backup — bước 06) phải đợi đủ ảnh.
- **03 trước 04:** phải biết **tài khoản gói cao nhất** mới biết Antigravity dùng tài khoản nào (Antigravity dùng đúng 1 tài khoản — tài khoản gói cao nhất). Phải có **folder gốc Drive** mới import được vào project Antigravity.
- **04 trước 06:** 2 folder (Skill antigravity + voice-backup) tạo **sau khi cài xong các skill cho Antigravity** (đã chốt). Chưa cài xong skill thì chưa tạo 2 folder.
- **06 cần tên giọng từ 02:** folder voice-backup đặt tên theo tên giọng, mà tên giọng do agent tự phân tích từ 10 ảnh nhân vật ở bước 02. Chưa có ảnh thì chưa có tên giọng, chưa tạo được folder voice-backup.
- **05 đặt sau 04:** Gemini là kênh riêng (không phụ thuộc Antigravity), nhưng giữ trong khối B3 của file gốc — làm sau khi setup Antigravity xong.
- **07 sau 06:** tải 38 file skill lên Muse là bước B4 — làm sau khi môi trường (Drive, Antigravity, Gemini, 2 folder) đã xong.
- **08 cuối cùng:** kiểm tra cuối phải đợi **tất cả** các bước 00–07 xong mới kiểm tra được đủ 11 mục. Không báo cáo "setup xong" khi chưa đủ 11/11.

## Các giá trị cần lấy từ khách lúc setup (không có sẵn trong bộ skill)

| Giá trị | Dùng để làm gì | Lấy ở bước nào |
|---|---|---|
| Tài khoản TikTok của khách | Đăng nhập TikTok, kiểm tra đúng tài khoản | 00 |
| Tài khoản Google của khách (1 tài khoản trở lên) | Đăng nhập Google, kiểm tra gói, chọn tài khoản gói cao nhất cho Antigravity + Drive; Flow luân phiên các tài khoản này | 00 |
| Secret key 2FA của từng tài khoản Google | Agent tự tạo mã 6 số qua 2fa.live để đăng nhập Google (không hỏi khách mã 6 số) | 00 |
| Mã OTP TikTok | Khách gõ vào chat khi agent hỏi, agent dùng mã đó đăng nhập TikTok | 01 |
| 10 ảnh nhân vật (nhiều góc) | Xác định nam/nữ + agent tự phân tích tên giọng + làm tài sản nhân vật | 02 |
| File Editfortiktok.zip | Gửi Antigravity cài (04) + giải nén vào folder "Skill antigravity" (06) — có sẵn trong `../external-skills/Editfortiktok.zip` | 04 |
| Link GitHub của skill humanizer | Cài skill humanizer vào Gemini (05) — xem `../external-skills/README.md` | 05 |
| 38 file skill đã giải nén (00–14) | Tải lên Muse (07) — có sẵn đủ 38 file trong `../bo-38-skill/` | 07 |

## Cấu trúc bộ skill

```text
setup-moi-truong/
├── README.md                          (file này — thứ tự + logic)
├── 00_xin-thong-tin-khach__SKILL.md
├── 01_dang-nhap-tiktok-google__SKILL.md
├── 02_xin-anh-nhan-vat__SKILL.md
├── 03_kiem-tra-goi-tao-drive__SKILL.md
├── 04_setup-antigravity__SKILL.md
├── 05_cai-humanizer-gemini__SKILL.md
├── 06_tao-2-folder__SKILL.md
├── 07_tai-38-file-skill__SKILL.md
└── 08_kiem-tra-cuoi-bao-cao__SKILL.md

(Các thư mục cùng cấp ở gốc repo)
../bo-38-skill/                        (chứa sẵn đúng 38 file plugin để tải 1 lần lên Muse)
../external-skills/                    (Editfortiktok.zip + link cài skill Gemini & Antigravity)
../docs/danh-sach-38-skill.md          (bảng kiểm kê đầy đủ 38 file)
```

## Quy tắc chung (áp dụng cho toàn bộ)

- Tối thiểu mỗi khách: **1 tài khoản TikTok + 1 tài khoản Google**. Mỗi chat tối đa **1 tài khoản TikTok**; tài khoản Google **không giới hạn**.
- **Antigravity dùng đúng 1 tài khoản** (tài khoản gói cao nhất). **Flow luân phiên nhiều tài khoản** để chia credit.
- Cấp quyền Antigravity: **cho phép tất cả, luôn luôn cho phép, không hỏi khách**.
- Không ghi mật khẩu/mã OTP/mã 2FA của khách vào file, vào skill hay vào bộ nhớ dài hạn. Mã OTP và mã 2FA chỉ dùng ngay trong lượt đăng nhập rồi thôi.
- Bộ skill này **KHÔNG chứa bất kỳ thông tin tài khoản nào** của khách hàng (không tên tài khoản TikTok, không email Google, không mật khẩu, không voice clone, không nhân vật, không Drive ID). Mọi giá trị tài khoản chỉ ghi dạng "lấy từ khách lúc setup".

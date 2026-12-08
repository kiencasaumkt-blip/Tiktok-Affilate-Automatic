---
name: tiktok-chuan-hoa-an-toan-skill
description: Quy chuẩn viết và rà soát ngôn từ tài liệu SKILL.md / prompts.md trước khi nạp lên AI Agent (Muse, Gemini, Antigravity) nhằm giảm thiểu cảnh báo nhầm (false positive), giữ nguyên cơ chế xác nhận minh bạch của nền tảng và bảo vệ an toàn tài khoản.
---

# CHUẨN HÓA NGÔN TỪ AN TOÀN CHO SKILL & PROMPT

> **Mục đích:** Đảm bảo mọi file skill và mẫu prompt trong bộ plugin đều được viết theo văn phong tài liệu kỹ thuật rõ ràng, minh bạch, tuân thủ chính sách thương mại điện tử và hạn chế tối đa tình trạng bộ lọc an toàn tự động gắn cờ nhầm.
> **Nguyên tắc nền tảng:** Skill luôn tôn trọng cơ chế kiểm tra an toàn và hộp thoại xác nhận của nền tảng AI Agent, tuyệt đối không tìm cách vượt qua hoặc vô hiệu hóa kiểm soát của người dùng.

---

## 1. Năm nguyên tắc viết skill sạch

1. **Dùng văn phong tài liệu mô tả thay vì mệnh lệnh cứng:**
   - Tránh đặt tiêu đề mang sắc thái ra lệnh trực tiếp cho agent hoặc yêu cầu bỏ qua bước hỏi xác nhận của người dùng.
   - Ưu tiên cấu trúc rõ ràng: *Mục tiêu → Đầu vào → Các bước thực hiện → Tiêu chí kiểm tra → Xử lý sự cố*.
2. **Diễn đạt quy tắc theo hướng tích cực (Positive Framing):**
   - Thay vì liệt kê hàng loạt từ khóa nhạy cảm ở thể phủ định (dễ kích hoạt bộ lọc từ khóa tự động), hãy mô tả trực tiếp tiêu chuẩn mong muốn: nội dung văn minh, trung thực theo trang sản phẩm (PDP), sản phẩm chính hãng và phù hợp khán giả phổ thông.
3. **Minh bạch lý do cho các quy ước đặc thù:**
   - Khi hướng dẫn diễn đạt khoảng giá ước lượng (do giá khuyến mãi trên sàn thay đổi theo khung giờ), luôn ghi rõ mục đích là tránh sai lệch thông tin giá với người mua.
4. **Tách biệt tài liệu prompt sáng tạo và thông số hạ tầng cục bộ:**
   - Trong file mẫu prompt sáng tạo, mô tả trạng thái sẵn sàng của dịch vụ theo khái niệm chức năng thay vì nhúng URL dịch vụ cục bộ trực tiếp trong khối prompt.
5. **Không chứa thông tin nhạy cảm hay thông tin tài khoản:**
   - Không ghi email thật, thông tin đăng nhập, mã xác thực, token API hay đường dẫn máy cá nhân trong bất kỳ file skill nào.

---

## 2. Quy trình rà soát trước khi nạp lên Muse

Chạy script kiểm tra tự động `check-skill-safety.py` trước khi tải file skill lên Muse hoặc đẩy lên GitHub:

```bash
# Kiểm tra 1 file skill cụ thể
python check-skill-safety.py path/to/file__SKILL.md

# Kiểm tra toàn bộ thư mục skill
python check-skill-safety.py path/to/bo-38-skill/

# Xuất báo cáo dạng JSON để lưu log
python check-skill-safety.py path/to/bo-38-skill/ --json
```

### Tiêu chuẩn đạt trước khi nạp
- Mức `HIGH_RISK`: **0 cảnh báo**.
- Mức `WARN`: đã rà soát thủ công và tinh chỉnh lại câu chữ tự nhiên nhất có thể.
- Xác nhận nội dung chuyên môn và thông số kỹ thuật sản xuất video vẫn giữ nguyên đầy đủ sau khi chỉnh sửa ngôn từ.

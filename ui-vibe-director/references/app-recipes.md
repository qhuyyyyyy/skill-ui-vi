# Công thức theo loại ứng dụng

Chọn một công thức rồi chỉnh. Mỗi công thức ghi: cấu trúc, thứ bậc (điều phải thấy trong 2 giây), component, điều cần tránh. Tên class lấy từ `minimal-ui-design/assets/components.css`.

## 1. Dashboard / phân tích

- **Cấu trúc:** khung app (`shell`) + sidebar; main gồm tiêu đề hai tông, hàng 3 stat card, một biểu đồ chính, rồi bảng hoặc danh sách chi tiết.
- **Thứ bậc:** (1) con số quan trọng nhất và xu hướng; (2) bộ chọn khoảng thời gian; (3) chi tiết.
- **Component:** `stat`, `card`, `seg`, `table`, `badge`. Biểu đồ theo mục "Biểu đồ" trong `minimal-ui-design/SKILL.md`.
- **Tránh:** 6 ô số ngang nhau, biểu đồ tròn nhiều màu, đổ gradient dưới đường, "Welcome back".

## 2. Công cụ tiện ích / tool desktop (dọn dẹp, chuyển đổi, quản lý file)

- **Cấu trúc:** tiêu đề + dòng trạng thái; 3 ô số tóm tắt; thanh công cụ (tìm kiếm, bộ lọc, chọn nhanh); **bảng dày** (tick, đường dẫn mono, dung lượng canh phải, mức rủi ro bằng `badge`); khung chi tiết (drawer hoặc panel dưới); thanh hành động dưới cùng.
- **Thứ bậc:** (1) tổng kết quả ("đã chọn 142 mục, 3,1 GB"); (2) một nút hành động chính; (3) bảng.
- **Component:** `stats`, `toolbar`, `seg`, `table`, `drawer`, `banner`, `toast`, `progress`.
- **Hành vi bắt buộc:** xem trước trước khi làm việc không đảo ngược; tiến độ có phần trăm thật và nút hủy; thông báo hoàn tất tự tắt sau 2 giây, lỗi thì ở lại; mục nguy hiểm không tick sẵn và không có ô chọn.
- **Tránh:** bảng thưa, nút hành động nào cũng nổi, hộp thoại xác nhận nhiều lớp.

## 3. Admin / CRUD (danh sách và chi tiết)

- **Cấu trúc:** bảng + bộ lọc ở trên; bấm một dòng mở `drawer` chi tiết; nút tạo mới mở `modal` form.
- **Thứ bậc:** (1) danh sách; (2) tìm kiếm và lọc; (3) hành động tạo mới.
- **Component:** `table`, `seg`/`tabs`, `drawer`, `modal`, `field`, `input`, `select`, `switch`, `menu` (hành động dòng).
- **Tránh:** form dài trong modal (dùng trang riêng), xóa không xác nhận, thiếu trạng thái rỗng.

## 4. Landing page

- **Cấu trúc:** thanh trên (logo, 3-4 liên kết, một nút); hero (tiêu đề một câu, mô tả một câu, một nút chính, một nút phụ, ảnh sản phẩm thật hoặc minh họa xám); dải số liệu hoặc logo khách hàng; 3 khối tính năng; một khối bằng chứng; bảng giá (tối đa 3 gói); câu hỏi thường gặp; chân trang.
- **Thứ bậc:** (1) lời hứa trong tiêu đề; (2) nút chính; (3) bằng chứng.
- **Nhịp:** khoảng cách giữa các khối 96-128px; nội dung tối đa ~1120px; đoạn văn <= 70 ký tự mỗi dòng.
- **Tránh:** gradient nền rực, 6 khối tính năng đều tăm tắp với emoji, nhiều CTA khác màu, hero chữ gradient.

## 5. Trang cài đặt

- **Cấu trúc:** cột trái là danh mục (`nav` hoặc `tabs`), cột phải là các nhóm cài đặt; mỗi nhóm một `card` có tiêu đề, mô tả ngắn, hàng điều khiển (`field`, `switch`).
- **Thứ bậc:** nhóm hay đổi nhất lên đầu; hành động nguy hiểm (xóa tài khoản) ở cuối, nút `btn-danger`.
- **Hành vi:** lưu tự động kèm toast, hoặc thanh "Lưu thay đổi" dính dưới; không trộn hai kiểu.
- **Tránh:** công tắc không nhãn, mô tả dài, cài đặt chồng cấp quá 2 tầng.

## 6. Đăng nhập / onboarding

- **Cấu trúc:** một cột giữa rộng 360-400px; logo đơn sắc, tiêu đề một câu, form, một nút chính, liên kết phụ. Onboarding: tối đa 3-4 bước, chỉ báo bước dạng chấm hoặc "2 trên 4" mono.
- **Thứ bậc:** (1) trường nhập; (2) nút chính; (3) liên kết phụ.
- **Tránh:** nền ảnh rực, nút đăng nhập mạng xã hội đủ màu, ép điền nhiều thông tin ngay từ đầu.

## 7. Ứng dụng di động

- **Cấu trúc:** thanh tiêu đề gọn; nội dung cuộn; thanh tab dưới (3-5 mục, icon + nhãn ngắn); nút hành động chính cố định dưới nếu cần.
- **Chuẩn:** vùng chạm >= 44px; chừa vùng an toàn (`env(safe-area-inset-*)`); chữ >= 14px; danh sách dùng `row` thay vì bảng; `modal` thành bottom sheet.
- **Tránh:** hamburger giấu điều hướng chính, hover làm điều kiện duy nhất, nút sát mép.

## 8. Chat / trợ lý AI

- **Cấu trúc:** cột trò chuyện giữa (tối đa ~720px); tin người dùng là khối `surface-3` canh phải, tin trợ lý là văn bản trơn không khung canh trái; ô nhập `textarea` tự giãn dính dưới kèm nút gửi; thanh bên lịch sử (tùy chọn).
- **Thứ bậc:** (1) cuộc trò chuyện; (2) ô nhập; (3) lịch sử.
- **Trạng thái:** đang trả lời (chấm mono hoặc `skeleton`), lỗi gửi (banner kèm nút thử lại), rỗng có 3 gợi ý câu hỏi.
- **Tránh:** avatar gradient, bong bóng đầy màu, hiệu ứng gõ chữ lòe loẹt, tự cuộn xuống khi người dùng đang đọc phía trên.

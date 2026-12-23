# Chữ trong giao diện (tiếng Việt)

Chữ cũng là thiết kế. Giọng: điềm đạm, cụ thể, như một người trợ lý giỏi và tôn trọng thời gian của bạn. Không hô hào, không chấm than, không giải thích điều hiển nhiên.

## Quy tắc

1. **Chữ thường câu** (chỉ viết hoa chữ đầu câu và tên riêng). Không IN HOA, không Viết Hoa Mọi Chữ Cái.
2. **Động từ rõ ràng cho nút**: "Tạo dự án", "Lưu thay đổi", "Xóa 12 tệp". Không "OK", "Submit", "Xác nhận" chung chung.
3. **Cụ thể và có con số**: "2,4 GB trong 318 mục" thay cho "nhiều dung lượng".
4. **Không dấu chấm than**, không "Oops", "Ôi", "Tuyệt vời". Không emoji.
5. **Ngắn**: tiêu đề <= 6 từ, mô tả <= 1 câu, toast <= 1 dòng.
6. **Nói việc cần làm khi có lỗi**, không nói lỗi kỹ thuật: "Nhập tên để tiếp tục", không "Field is required".
7. **Nhất quán thuật ngữ**: một khái niệm một từ ("dự án" không lẫn "project"/"công trình"). Giữ từ chuyên ngành thông dụng (email, file, upload) nếu người dùng quen; ưu tiên "tệp", "tải lên" khi giao diện tiếng Việt hoàn toàn.
8. **Xưng hô trung tính**: tránh "bạn/tôi" lặp lại; dùng câu mệnh lệnh ngắn hoặc danh từ ("Cài đặt", "Lưu").
9. **Không dịch word-by-word** từ tiếng Anh; đọc to thử xem có tự nhiên không.

## Mẫu theo ngữ cảnh

| Ngữ cảnh | Nên | Tránh |
|---|---|---|
| Tiêu đề trang | "Dự án" + phụ "Tháng 10, 2026" | "Chào mừng trở lại!" |
| Nút chính | "Tạo dự án" | "Bắt đầu ngay hôm nay!!!" |
| Nút hủy | "Hủy" | "Không, cảm ơn" |
| Xác nhận xóa | "Xóa 12 tệp?" / "Các tệp sẽ được chuyển vào Thùng rác." | "Bạn có chắc chắn muốn xóa không???" |
| Rỗng | "Chưa có dự án nào" + "Tạo dự án" | "Chưa có gì ở đây :(" |
| Loading | "Đang tải" | "Vui lòng chờ trong giây lát..." |
| Thành công | "Hoàn tất: đã lưu" | "Thành công rồi!" |
| Lỗi mạng | "Không kết nối được. Kiểm tra mạng rồi thử lại." | "Đã xảy ra lỗi không xác định" |
| Lỗi nhập | "Mật khẩu cần ít nhất 8 ký tự" | "Mật khẩu không hợp lệ" |
| Placeholder | "Ví dụ: Chiến dịch mùa xuân" | "Nhập vào đây" |
| Thông báo tiến độ | "Bắt đầu: quét sâu" / "Hoàn tất: quét 42 mục" | "Đang xử lý, vui lòng không tắt" |

## Số, ngày, đơn vị (vi-VN)

- Số: dấu chấm ngăn nghìn, dấu phẩy thập phân: `1.234,5`. Trong code dùng `toLocaleString("vi-VN")` hoặc `Intl.NumberFormat("vi-VN")`.
- Tiền: `1.250.000 ₫` (ký hiệu sau số, cách một khoảng).
- Ngày: `13/11/2026` hoặc `13 tháng 11, 2026`; thời gian tương đối: "2 giờ trước", "Hôm qua".
- Dung lượng: `4,2 GB`, `860 MB` (chữ hoa đơn vị, cách một khoảng). Phần trăm: `62%` (không cách).
- Mono và tabular cho mọi cột số để canh thẳng.

## Độ dài khi hiển thị

Tiếng Việt thường dài hơn tiếng Anh 10-30%. Thiết kế nút, tab, nhãn có chỗ dư; không đặt chiều rộng cố định cho nhãn. Kiểm cả hai ngôn ngữ nếu giao diện đa ngữ.

## Kiểm nhanh một màn hình

- [ ] Không dấu chấm than, emoji, IN HOA
- [ ] Nút nêu hành động cụ thể; không "OK"
- [ ] Số có đơn vị và cùng một kiểu định dạng
- [ ] Lỗi nói việc cần làm
- [ ] Trạng thái rỗng có một hành động tiếp theo

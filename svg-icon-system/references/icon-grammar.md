# Ngữ pháp icon: công thức dựng hình

## Lưới
Canvas 24x24. Đường chuẩn: vuông 18x18 (3..21), tròn đường kính 18, chữ nhật dọc 15x18, chữ nhật ngang 18x15. Hình chính nằm trên đường chuẩn để các icon có "trọng lượng" ngang nhau.

## Công thức
- **Khung + chi tiết**: chữ nhật bo (rx 2-3) + một đường bên trong. (sidebar, calendar, credit-card, terminal, mail)
- **Các lớp xếp chồng**: chevron/hình thoi lặp lại lệch 4px. (layers)
- **Ký hiệu + đường nền**: nét đơn giản đặt trên một đường 1.5px. (download, upload)
- **Người**: đầu tròn r 3.5 + vai là cung hở; người thứ hai chỉ là cung một phần phía sau. (users, user)
- **Biểu đồ**: đường gấp khúc với một đầu mũi tên; cột đơn giản không có trục ở cỡ 24px. (trending-up, bar-chart)
- **Giấy**: chữ nhật dọc đáy răng cưa, 2 dòng chữ (receipt); chữ nhật có góc gập (file).
- **Vòng tròn + ký hiệu**: tròn r 8.5 + một nét hoặc chấm bên trong. (info, help-circle, check-circle, x-circle, clock)
- **Hình khối 3D đơn giản**: lục giác + 3 đường nối tâm. (package)
- **Mũi tên vòng**: cung hở khoảng 270° + một đầu mũi tên nhỏ ở đầu cung. (refresh, rotate-ccw)
- **Dấu chấm bằng nét**: dùng nét dài 0.01 (`M12 16.5v.01`) với `round` cap để ra chấm tròn đều, thay vì `circle` tô đặc. (info, alert-triangle)

## Bảng ẩn dụ
| Khái niệm | Nên dùng | Tránh |
|---|---|---|
| Tổng quan/trang chủ | 4 ô vuông bo (grid) | ngôi nhà có ống khói |
| Tin nhắn/hộp thư | khay (inbox), phong bì đơn giản (mail) | phong bì có tia sáng |
| Dự án | các lớp (layers) | tên lửa |
| Con người | hai người (users), một người (user) | bắt tay |
| Tiền/hóa đơn | biên lai, thẻ | túi tiền đô |
| Báo cáo | đường xu hướng, cột | biểu đồ tròn nổ tung |
| Cài đặt | thanh trượt (sliders) | bánh răng 8 răng |
| Thông báo | chuông đơn giản | chuông có sóng âm |
| Tìm kiếm | tròn + cán | kính lúp có vệt sáng |
| Xóa | thùng rác (trash) | dấu X đỏ to |
| Khôi phục/hoàn tác | mũi tên vòng ngược (rotate-ccw) | đồng hồ có mũi tên |
| Làm mới | mũi tên vòng thuận (refresh) | hai mũi tên đối nhau |
| Bảo vệ/an toàn | khiên (shield, shield-check) | khiên có vương miện |
| Cảnh báo | tam giác + dấu chấm than nét (alert-triangle) | đèn báo đỏ |
| Thông tin/trợ giúp | tròn + i (info), tròn + ? (help-circle) | bóng đèn |
| Khóa/riêng tư | ổ khóa (lock) | chìa khóa to |
| Ổ đĩa/lưu trữ | hộp ổ đĩa (hard-drive), trụ dữ liệu (database) | đám mây có mũi tên |
| Mở liên kết ngoài | hộp + mũi tên chéo (external-link) | quả địa cầu có mũi tên |
| Mã/lệnh | ngoặc nhọn (code), cửa sổ lệnh (terminal) | robot |
| Giao diện sáng/tối | mặt trời (sun), trăng khuyết (moon) | bóng đèn |

## Lỗi thường gặp
1. Độ dày nét lẫn lộn (1.5 và 2). Sửa: chạy script kiểm tra.
2. Chi tiết cách nhau dưới 1.5px. Sửa: bỏ chi tiết.
3. Trộn hình tô đặc với hình viền. Sửa: toàn bộ dùng viền.
4. Màu cứng trong file. Sửa: chỉ `currentColor`.
5. Lệch trọng tâm thị giác. Sửa: nhích 0.5px.
6. Bán kính bo khác nhau giữa các icon. Sửa: chọn 2 hoặc 3 giá trị và giữ nguyên.
7. Mũi tên vòng có đầu mũi tên không chạm vào cung. Sửa: đặt góc đầu mũi tên đúng tại điểm cuối cung.

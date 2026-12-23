# Công thức bố cục

## Nguyên tắc chung

- Lưới 4px; nhịp dọc giữa các khối cùng cấp 12-16px; giữa các nhóm lớn 24-32px; giữa các section landing 96-128px.
- Độ rộng nội dung: app tối đa ~1200px; văn bản đọc tối đa 70 ký tự mỗi dòng (~640px); form 360-480px.
- Mọi thứ canh theo một đường lề chung; không để hai khối cùng cấp lệch nhau vài pixel.
- Dựng ở **1440px và 375px ngay từ đầu**; kiểm thêm 1024px.

## Điểm ngắt

| Điểm ngắt | Thay đổi |
|---|---|
| <= 760px | sidebar thành thanh nav cuộn ngang ở trên; lưới thống kê 1 cột; padding main 16px; tiêu đề 22/28; bảng cuộn ngang trong khung |
| 761-1100px | giữ sidebar; lưới thống kê 3 cột nếu đủ chỗ, không thì 2 |
| >= 1101px | bố cục đầy đủ, nội dung giới hạn ~1200px |

Chống tràn ngang: cột lưới chứa bảng dùng `minmax(0, 1fr)`; phần tử flex/grid có `min-width: 0`; bảng đặt trong `table-wrap` (đã `overflow: auto`); ảnh `max-width: 100%`.

## Khung app (shell)

`stage` > `shell` (sidebar 240px + main). Sidebar: logo, ô tìm kiếm, nhãn mục mono, `nav`. Main: tiêu đề hai tông, hàng thống kê, thanh công cụ, nội dung. Dùng class có sẵn trong `components.css`; xem `reference-data-app.html`.

## Dashboard

Hàng 1: tiêu đề + bộ chọn khoảng thời gian (phải). Hàng 2: 3 stat card. Hàng 3: biểu đồ chính (2/3) + danh sách phụ (1/3). Hàng 4: bảng chi tiết. Không quá 5 vùng nội dung trên một màn hình.

## Danh sách và chi tiết (master-detail)

Bảng toàn chiều rộng; bấm hàng mở `drawer` bên phải (420px). Trên di động drawer chiếm toàn màn hình, nút đóng ở trên cùng.

## Landing page

| Khối | Nội dung | Ghi chú |
|---|---|---|
| Thanh trên | logo, 3-4 liên kết, 1 nút | dính trên khi cuộn, nền `--bg`, viền dưới 1px |
| Hero | tiêu đề <= 12 từ, mô tả 1-2 câu, nút chính + nút phụ, ảnh sản phẩm | tiêu đề 40-56px, 400/500, hai tông |
| Bằng chứng | 3-4 số liệu hoặc logo xám | số mono tabular |
| Tính năng | 3 khối (hoặc 2x2): icon line, tiêu đề, 1-2 câu | không phải 6 khối đều tăm tắp |
| Chi tiết | xen kẽ ảnh và chữ, 2-3 hàng | mỗi hàng một ý |
| Giá | tối đa 3 gói, gói khuyên dùng viền `--border-strong` | không làm nổi bằng màu chói |
| FAQ | 5-7 câu, mở rộng bằng `details` | chữ ngắn |
| Cuối trang | một câu + một nút, rồi chân trang 3-4 cột liên kết | |

## Trang cài đặt

Hai cột (danh mục / nội dung) ở màn rộng, một cột có `tabs` ở màn hẹp. Mỗi nhóm: `card` > tiêu đề 14/500, mô tả 13 text-2, các hàng `field`/`switch` cách nhau 16px. Vùng nguy hiểm tách riêng.

## Đăng nhập và onboarding

Căn giữa cả hai chiều, cột rộng 360-400px. Onboarding: một câu hỏi mỗi bước, nút "Tiếp tục" (chính) và "Bỏ qua" (ghost), chỉ báo bước mono.

## Di động

Thanh tab dưới 56px cộng vùng an toàn; vùng chạm >= 44px; một cột; `modal` thành bottom sheet bo 20 hai góc trên; tránh hover; chữ >= 14px; viền và khoảng cách giữ nguyên thang.

## Ánh xạ nhanh: rộng sang hẹp

| Rộng | Hẹp |
|---|---|
| sidebar | nav cuộn ngang hoặc tab dưới |
| bảng nhiều cột | bảng cuộn ngang hoặc `list` |
| drawer bên | toàn màn hình |
| thanh công cụ một hàng | xuống dòng; nút chính xuống hàng riêng |
| 3 cột thống kê | 1 cột |

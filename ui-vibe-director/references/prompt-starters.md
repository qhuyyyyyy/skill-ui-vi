# Prompt mẫu cho vibe coder

Dán nguyên văn, thay phần trong `[ ]`. Thư mục skill phải nằm trong dự án hoặc trong thư mục skill của công cụ. Nếu công cụ không hỗ trợ skill, thêm dòng đầu: "Đọc ui-vibe-director/SKILL.md và làm đúng từng bước."

## 1. Làm app mới

```
Dùng skill ui-vibe-director. Làm [mô tả app: ai dùng, làm gì].
Màn hình cần có: [danh sách]. Ngôn ngữ giao diện: [tiếng Việt / English].
Làm bằng [một file HTML / React + Tailwind]. Chạy audit và chụp ảnh review
trước khi báo xong. Chỉ hỏi tôi nếu thật sự bị chặn.
```

## 2. Làm đẹp app đang có (redesign)

```
Dùng skill ui-vibe-director ở chế độ retrofit cho dự án này.
Giữ nguyên chức năng và cấu trúc dữ liệu, chỉ đổi giao diện.
Bắt đầu bằng audit_ui.py để có bản đồ lỗi, sửa theo từng cụm, chụp ảnh trước/sau.
```

## 3. Tool Windows bằng Python

```
Dùng skill ui-vibe-director, đọc minimal-ui-design/references/platforms.md phần Tkinter.
Làm tool [mô tả] chạy trên Windows 10/11, không mở trình duyệt, dùng tk_theme.py.
Một nút chính mỗi màn hình, bảng dày, thông báo tiến độ có phần trăm.
```

## 4. Landing page

```
Dùng skill ui-vibe-director, công thức Landing page.
Sản phẩm: [một câu]. Đối tượng: [ai]. Hành động mong muốn: [đăng ký / mua / liên hệ].
Nội dung chữ thực tế bằng [ngôn ngữ], không lorem ipsum. Tối đa 3 gói giá.
```

## 5. UI trông như AI làm, sửa giúp tôi

```
UI này nhìn như AI sinh (neon, emoji, glow). Dùng ui-design-audit để quét,
rồi minimal-ui-design để sửa. Báo cáo: số lỗi trước/sau và 3 thay đổi lớn nhất
kèm code trước/sau. Không đổi chức năng.
```

## 6. Thêm màu thương hiệu

```
Thêm màu thương hiệu [#hex] cho dự án này theo mục "màu thương hiệu" trong
minimal-ui-design. Chỉ dùng cho nút chính và chỉ báo đang chọn. Chạy check_contrast.py.
```

## 7. Thêm chế độ sáng/tối

```
Dùng tokens.css có sẵn, đặt data-theme="auto" và thêm nút đổi sáng/tối.
Chụp ảnh ở cả hai chế độ và kiểm tương phản.
```

## Mẹo viết yêu cầu tốt

- Nói **ai dùng, làm gì nhiều nhất, hành động chính**: đó là 3 thứ quyết định thiết kế.
- Đưa dữ liệu thật hoặc gần thật (vài dòng mẫu), AI sẽ dựng bố cục đúng hơn nhiều.
- Muốn "giống" thứ gì thì đưa ảnh chụp, nói rõ lấy **cấu trúc** hay **cảm giác**.
- Sau khi có bản đầu, sửa theo cụm ("bảng thưa quá", "nút chính chưa nổi") thay vì "làm đẹp hơn".

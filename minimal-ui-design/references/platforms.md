# Quy đổi sang các nền tảng

Nguyên tắc không đổi ở mọi nền tảng: cùng token, cùng thứ bậc, một hành động chính mỗi màn hình, không emoji, đủ trạng thái. Chỉ phương tiện thể hiện thay đổi.

## Web (mặc định)

HTML + CSS thuần với `tokens.css` + `components.css`; icon từ sprite. Một file cho tool và demo. Không cần build.

## React + Tailwind

- Map token: `design-tokens.md`. Import `tokens.css` một lần; component dùng `className` từ Tailwind đã map token, hoặc dùng thẳng class của `components.css`.
- Icon: `python svg-icon-system/scripts/build_sprite.py svg-icon-system/assets/icons -o src/icons --react` sinh `icons.tsx` với `<Icon name="trash" />` có kiểu (typed).
- Không thêm thư viện UI nặng. Nếu dự án đã có shadcn/ui, ánh xạ biến theo `design-tokens.md`.
- Trạng thái và focus: giữ như HTML (`:focus-visible`, `aria-*`); modal/drawer theo `components-extended.md`.

## Tkinter / ttk (tool Windows 10/11 bằng Python)

Dùng `assets/tk_theme.py`:

```python
import tkinter as tk
from tk_theme import enable_dpi, apply_theme, dark_titlebar, button, label, P
enable_dpi()                      # trước tk.Tk()
root = tk.Tk(); apply_theme(root); dark_titlebar(root)
button(root, "Quét sâu", scan, primary=True).pack()
```

Quy tắc riêng của Tk:
- **Không bo góc, không bóng**: bù bằng viền 1px (`highlightthickness=1`), bậc sáng surface, khoảng trắng rộng.
- **Treeview** là bảng chính: `rowheight=30`, tiêu đề phẳng; chỉ tô màu theo **cả hàng** bằng `tag_configure` (không tô từng ô): dùng màu `caution` cho hàng cần cân nhắc, `text-1` cho bình thường.
- **Checkbox trong bảng**: cột đầu hiển thị `[x]` và `[ ]` (mono), bấm cột đó để chuyển; không dùng ký tự emoji/ký hiệu đặc biệt.
- **Một nút chính** mỗi màn hình (`primary=True`), còn lại nút trung tính; tiến độ bằng `ttk.Progressbar` dạng determinate có phần trăm bằng chữ và nút hủy.
- **Chạy việc nặng ở thread phụ**, đưa kết quả về UI bằng `queue` + `root.after`; không để giao diện đứng hình.
- Không mở trình duyệt; cửa sổ riêng, `minsize` hợp lý, hỗ trợ DPI (`enable_dpi`).
- Giới hạn: Tk không có icon SVG; dùng chữ hoặc vẽ bằng `Canvas` nếu thật cần. Ghi rõ khi một phần của hệ không thực hiện được.

## Electron / Tauri / pywebview

Dùng bản web nguyên vẹn (`tokens.css` + `components.css` + sprite). Khung cửa sổ: nền `--bg`, thanh tiêu đề gốc của hệ điều hành (tối ưu cho Windows 11); tắt `-webkit-user-select` chỉ ở vùng kéo cửa sổ. Dữ liệu cục bộ, chạy offline: không CDN, font tự host.

## WPF / WinUI (XAML)

Ánh xạ token thành `ResourceDictionary`:

```xml
<Color x:Key="Bg">#0A0A0A</Color>  <Color x:Key="Surface2">#141414</Color>  <Color x:Key="Surface3">#1C1C1C</Color>
<Color x:Key="Text1">#F2F2F2</Color> <Color x:Key="Text2">#A1A1A1</Color> <Color x:Key="Text3">#6B6B6B</Color>
<SolidColorBrush x:Key="BorderBrush" Color="#FFFFFF" Opacity="0.06"/>
<CornerRadius x:Key="RadiusMd">10</CornerRadius>
```

Font `Segoe UI Variable`; chiều cao điều khiển 36; viền 1px; không dùng hiệu ứng Acrylic/Mica quá đà (tối đa một vùng).

## Di động (React Native / Flutter / SwiftUI)

- Dùng đúng giá trị token (màu, spacing, bo góc); font hệ thống (San Francisco, Roboto) hoặc Inter.
- Vùng chạm >= 44pt; tôn trọng vùng an toàn; thanh tab dưới 3-5 mục; `modal` thành bottom sheet.
- Thay hover bằng trạng thái pressed (nền xuống một bậc, 100ms). Tôn trọng cài đặt giảm chuyển động của hệ điều hành.
- Icon: xuất từ `assets/icons` sang SVG/PDF vector; giữ nét 1.5 trên lưới 24.

## Bảng chọn nhanh

| Bạn đang làm | Dùng |
|---|---|
| tool/demo một trang | HTML + `tokens.css` + `components.css` |
| web app có sẵn React | Tailwind map hoặc class của `components.css` + `icons.tsx` |
| tool Windows bằng Python, không trình duyệt | `tk_theme.py` |
| ứng dụng desktop bằng web | Electron/Tauri/pywebview với bản web |
| ứng dụng .NET | `ResourceDictionary` từ token |
| app điện thoại | token + quy tắc di động ở trên |

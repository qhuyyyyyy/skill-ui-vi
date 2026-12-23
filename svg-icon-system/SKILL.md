---
name: svg-icon-system
description: Bộ icon line tối giản, nhất quán dạng SVG inline (lưới 24px, nét 1.5px, currentColor) gồm 63 icon dựng sẵn và script dựng sprite hoặc component React có kiểu, thay cho emoji hay các thư viện icon lộn xộn. Dùng mỗi khi UI cần icon - điều hướng, nút, trạng thái rỗng, dashboard, landing, tool - hoặc khi người dùng nói "icon", "biểu tượng", "đừng dùng emoji", "icon bị lộn xộn", hoặc khi bạn sắp gõ emoji hay import một gói icon. Cũng dùng để vẽ icon mới khớp với bộ có sẵn.
---

# Hệ thống icon SVG

Không bao giờ dùng emoji làm icon. Không trộn các gói icon. Vẽ hoặc dùng lại icon theo cùng một "ngữ pháp" để cả bộ nhìn như một bàn tay vẽ.

## Ngữ pháp (mọi icon phải tuân thủ tất cả)

| Thuộc tính | Giá trị |
|---|---|
| Canvas | `viewBox="0 0 24 24"`, vùng vẽ từ 3 đến 21 (đệm 3px) |
| Nét | 1.5px, `stroke-linecap="round"`, `stroke-linejoin="round"` |
| Tô | `none` (không tô đặc, trừ chấm nhỏ của icon `more`) |
| Màu | `stroke="currentColor"`; màu đặt bằng CSS ở phần tử cha, không đặt trong file |
| Bo góc | 2 cho hình vuông/chữ nhật, 3 cho khung lớn |
| Ẩn dụ | một ý, 2-4 hình cơ bản, không chi tiết biến mất ở 16px |
| Cân bằng thị giác | hình tròn to hơn hình vuông một chút; canh theo tâm thị giác |
| Kích thước hiển thị | 16, 18 hoặc 20px; không scale làm đổi độ dày nét |

Đọc `references/icon-grammar.md` khi vẽ icon mới (công thức dựng hình, bảng ẩn dụ, lỗi thường gặp).

## Bộ icon có sẵn (63)

`assets/icons/` chia theo nhóm:

- **Điều hướng:** grid, inbox, layers, users, user, sidebar, menu, folder, file, log-out
- **Mũi tên và chỉ hướng:** chevron-up, chevron-down, chevron-left, chevron-right, arrow-up, arrow-down, arrow-left, arrow-right, external-link
- **Hành động:** plus, minus, check, x, search, filter, edit, trash, copy, download, upload, refresh, rotate-ccw (khôi phục/hoàn tác), link, play
- **Trạng thái và thông báo:** info, help-circle, check-circle, x-circle, alert-triangle, bell, shield, shield-check, lock, eye
- **Dữ liệu và hệ thống:** hard-drive, database, package, terminal, code, globe, sliders, clock, calendar
- **Tài chính và biểu đồ:** receipt, credit-card, trending-up, bar-chart
- **Khác:** more, mail, image, star, sun, moon

Xem toàn bộ bằng `python scripts/build_sprite.py assets/icons -o build --preview` rồi mở `build/preview.html`.

## Dựng và dùng

```bash
python scripts/build_sprite.py assets/icons -o build --preview          # sprite.svg + preview.html
python scripts/build_sprite.py assets/icons -o src/icons --react         # thêm icons.tsx có kiểu
```

HTML (chèn nội dung `sprite.svg` một lần ngay sau `<body>`):

```html
<svg class="icon" aria-hidden="true"><use href="#i-inbox"/></svg>
```

`components.css` đã có sẵn `.icon` (18px, màu text-3). Trong nav: icon lên text-1 khi hover hoặc đang chọn.

React (sau khi chạy với `--react`):

```tsx
import { Icon } from "./icons";
<Icon name="trash" size={16} />   // IconName được kiểm kiểu; mặc định aria-hidden
```

## Quy trình tạo icon mới

1. Gọi tên ẩn dụ bằng một danh từ ("receipt", "layers"). Ưu tiên ẩn dụ phổ biến, đừng "sáng tạo" quá.
2. Phác tối đa 4 hình cơ bản trên lưới 24: `rect`, `circle`, `path`, `line`. Tọa độ làm tròn về 0.5.
3. Viết với đủ thuộc tính gốc ở bảng ngữ pháp (copy từ bất kỳ file nào trong `assets/icons`).
4. Chạy `scripts/build_sprite.py` - script từ chối nét sai, màu cứng, tên sai quy ước.
5. Render ở 16px và 24px để kiểm độ rõ; so độ đậm với icon bên cạnh; chừa tối thiểu 2px giữa các nét song song.
6. Lưu `kebab-case.svg` vào thư mục icon của dự án.

## Khớp với bộ icon đã có

Nếu dự án đã có icon, đo trước: độ dày nét, bán kính bo, độ đệm canvas. Dùng đúng các số đó thay cho mặc định, và cập nhật hằng số trong script kiểm tra nếu cần.

## Minh họa (vật thể lớn)

Với vật thể chính (thẻ, thiết bị) đừng kéo giãn icon. Vẽ riêng một SVG xám có gradient rất nhẹ và bóng mềm; xem thẻ kính đen trong `minimal-ui-design/references/components.md`.

## Khả năng tiếp cận

Icon trang trí: `aria-hidden="true"`. Nút chỉ có icon: đặt `aria-label` trên nút, không trên SVG. Vùng bấm tối thiểu 32px (44px trên cảm ứng) dù icon chỉ 16-18px.

## Tool không dùng SVG (Tkinter)

Tkinter không vẽ SVG sẵn: dùng nhãn chữ, hoặc vẽ icon đơn giản bằng `Canvas` theo cùng ngữ pháp nét 1.5. Đừng thay bằng emoji.

---
name: minimal-ui-design
description: Hệ thiết kế UI tối giản, cao cấp, tiết chế (graphite/đơn sắc, không neon, không emoji) kèm token, thư viện component CSS sẵn dùng, công thức bố cục, trạng thái, chữ trong UI, và bản quy đổi cho Tailwind, Tkinter, Electron, di động. Dùng mỗi khi thiết kế hoặc code giao diện: dashboard, SaaS, landing, trang cài đặt, admin, tool, app desktop; khi người dùng nói "UI", "giao diện", "làm đẹp", "tối giản", "xịn", "premium", "vibecoding UI", hoặc chê UI rẻ tiền, lòe loẹt, neon, tím tím, đầy emoji. Dùng trước khi viết bất kỳ front-end nào để bản nháp đầu đã sạch đẹp.
---

# Thiết kế UI tối giản (v2)

Mục tiêu: giao diện như do một product designer senior làm, không phải đồ "AI sinh". Hình mẫu: từ dashboard tím neon, emoji, glow, chữ đậm, dấu chấm than sang dashboard graphite với viền mảnh, icon line tự vẽ, chữ hai tông, metadata mono và đúng một màu nhấn có ý nghĩa.

**Tiết chế chính là phong cách.** Mỗi phần tử phải xứng đáng có mặt. Phân vân thì: bỏ bớt, rồi giảm độ tương phản, rồi giảm kích thước - đúng thứ tự đó.

Làm cả dự án từ đầu: dùng skill `ui-vibe-director` (đường đi từ brief đến kiểm). File này là bộ quy chuẩn thiết kế.

## Bộ tài nguyên

| File | Dùng để |
|---|---|
| `assets/tokens.css` | nguồn chuẩn của màu, spacing, bo góc, cỡ điều khiển, z-index (tối/sáng/auto) |
| `assets/components.css` | class sẵn dùng: nút, form, tab, bảng, modal, drawer, toast, trạng thái, khung app |
| `assets/reference-data-app.html` | mẫu hoàn chỉnh: bảng + lọc + drawer + modal + toast + loading + empty |
| `assets/reference-dashboard.html` | mẫu dashboard (stat card, biểu đồ, sidebar) |
| `assets/tk_theme.py` | theme Tkinter cho tool Windows |
| `references/` | components, components-extended, layouts, states-and-motion, copywriting, platforms, design-tokens, before-after |

## Quy trình

1. **Chốt thứ bậc nội dung 3 cấp** trước khi viết markup: điều phải thấy trong 2 giây; hành động chính; thông tin phụ.
2. **Nạp token và component.** Copy `tokens.css` và `components.css`. Không tự bịa màu, bo góc, spacing. Không viết mã hex thô trong component.
3. **Bố cục trên lưới 4px** (`references/layouts.md`): sidebar 240-264px, nội dung tối đa ~1200px, padding card 20-24px, khoảng cách 12-16px.
4. **Icon**: skill `svg-icon-system` (lưới 24px, nét 1.5px, `currentColor`). Không emoji, không trộn thư viện.
5. **Typography**: sans cho UI và số, mono cho metadata; hai độ đậm (400 và 500).
6. **Ghép component** từ `components.css`; thiếu thì thêm theo `references/components-extended.md`.
7. **Trạng thái**: hover, focus-visible, active, disabled, loading, empty, lỗi (`references/states-and-motion.md`).
8. **Chữ trong UI**: theo `references/copywriting.md`.
9. **Tự kiểm**: `ui-design-audit` (0 lỗi) rồi vòng ảnh `ui-review-loop`; đối chiếu checklist cuối.

## Luật cứng (không bao giờ vi phạm)

- Không emoji ở bất cứ đâu trong UI (nhãn, nút, tiêu đề, trạng thái rỗng, toast). Dấu tick và ký hiệu cũng dùng icon SVG.
- Không neon, không màu bão hòa cao làm nền, chữ hay glow. Không gradient tím/indigo mặc định.
- Không glow: không box-shadow có màu, không text-shadow, không quầng blur.
- Không chữ gradient, không nút gradient. Gradient chỉ là chênh sáng gần như không thấy (<= 6% độ sáng) hoặc nền trang.
- Tối đa 2 chỗ dùng kính mờ/backdrop-blur mỗi màn hình, không dùng để trang trí.
- Không dấu chấm than, không "!!", không văn hô hào. Viết thường câu, điềm đạm, cụ thể.
- Không badge hình viên thuốc màu sáng. Badge mặc định trung tính; biến thể ngữ nghĩa chỉ đổi màu chữ và nền pha 8%.
- Không in đậm tràn lan. Thứ bậc đến từ cỡ chữ, độ sáng và khoảng cách.
- Không `#000` tuyệt đối làm nền, không `#fff` tuyệt đối làm chữ (nền card trắng ở giao diện sáng là ngoại lệ đã có trong token).
- Không trộn icon từ nhiều bộ; không trộn độ dày nét.
- Không bỏ `outline` mà không thay bằng kiểu focus khác.

## Màu

Trung tính chiếm ~95% màn hình. Màu ngữ nghĩa chỉ xuất hiện khi có ý nghĩa.

| Vai trò | Token | Dùng cho |
|---|---|---|
| nền trang | `--bg` | ngoài khung app |
| surface 1/2/3 | `--surface-1/2/3` | sidebar và khung / card / hover, đang chọn, keycap |
| viền | `--border`, `--border-strong` | mọi đường chia 1px; viền input và nút |
| chữ | `--text-1/2/3` | tiêu đề và số chính / nội dung, nhãn / metadata, placeholder |
| tích cực | `--positive` | tăng, thành công, đang chạy |
| tiêu cực | `--negative` | giảm, lỗi, nguy hiểm |
| cảnh báo | `--caution` | cần cân nhắc, sắp đầy, chưa chắc |
| điểm nhấn | `--accent`, `--accent-fg` | nút chính, công tắc bật, gạch tab; mặc định trung tính |

Quy tắc: mỗi vùng chỉ một màu nhấn; màu ngữ nghĩa chỉ dùng cho **chữ và nền pha 8%**, không tô mảng lớn; chart dùng `--chart-1..5` đã dịu với nét mảnh 1.5px. Chữ ngữ nghĩa >= 4.5:1; text-2 >= 4.5:1; text-3 chỉ cho metadata không quan trọng (>= 3:1). Chạy `ui-design-audit/scripts/check_contrast.py` mỗi khi đổi màu.

Chiều sâu đến từ **bậc sáng và viền 1px**, không phải đổ bóng. Bóng chỉ cho lớp nổi (menu, dialog): `--shadow-pop`.

### Giao diện sáng, tối, tự động

Mặc định tối. `data-theme="light"` ép sáng, `data-theme="auto"` theo hệ điều hành (kèm nút đổi). Chụp và kiểm cả hai chế độ khi giao việc. Theme sáng giữ nguyên quan hệ độ sáng giữa các surface.

### Màu thương hiệu (khi người dùng cần)

Chỉ đổi hai biến, không thêm màu khác:

```css
:root { --accent: #3b6fd4; --accent-fg: #ffffff; }   /* ví dụ: bão hòa <= 60%, chữ trên nền accent >= 4.5:1 */
```

Chỉ dùng cho nút chính, công tắc bật, gạch tab đang chọn, liên kết. Không dùng cho nền lớn, không glow, không gradient. Kiểm tương phản của `--accent-fg` trên `--accent` bằng tay (>= 4.5:1) và chạy lại `check_contrast.py`.

## Typography

- Sans: Inter / Geist / system-ui (Segoe UI Variable trên Windows 11). Mono: Geist Mono / JetBrains Mono / Cascadia Mono.
- Thang (px / line-height): 11/16 meta, 12/16 nhãn, 13/20 body nhỏ, 14/20 body, 16/24 lead, 22/28 tiêu đề, 32/36 display, 40/44 số lớn. Chỉ chọn trong thang.
- Độ đậm: 400 nội dung, 500 nhãn và nav, 600 hiếm. Không bao giờ 700+.
- **Tiêu đề hai tông**: phần chính text-1, phần phụ text-3 (`Dự án <span>Tháng 10, 2026</span>`).
- **Mono cho metadata**: nhãn mục, số đếm, delta, đường dẫn, keycap, mốc thời gian. Chữ thường câu, không IN HOA giãn chữ.
- Số: `font-variant-numeric: tabular-nums`, số lớn siết `-0.02em`, canh phải trong bảng.
- **Tiếng Việt và ngôn ngữ có dấu:** giữ line-height >= 1.4 cho body (thang trên đã đạt); kiểm font có đủ glyph tiếng Việt (Inter, Segoe UI có; font tùy chọn thiếu thì dùng font dự phòng); chữ tiếng Việt thường dài hơn tiếng Anh 10-30%, chừa chỗ cho nút và nhãn.

## Bố cục và spacing

- Thang spacing bố cục: 4, 8, 12, 16, 20, 24, 32, 48, 64. Bên trong điều khiển được dùng thêm 2, 6, 10, 14.
- Bo góc: 6 (keycap, badge), 10 (input, nút, nav item), 14 (card), 20 (khung app). Bo lồng = bo ngoài trừ padding.
- Chiều cao điều khiển: 28 (nhỏ), 36 (chuẩn), 40 (ô tìm kiếm, lớn); hàng bảng 44 (36 ở chế độ dày). Trên cảm ứng tối thiểu 44.
- Card: viền 1px, surface-2, padding 20-24px. Nhãn trên (text-2), giá trị lớn (text-1), delta dưới (mono, màu ngữ nghĩa).
- Ưu tiên khoảng trắng hơn đường chia; không card lồng card.
- Mỗi view một hành động chính: `btn-primary`. Còn lại trung tính hoặc ghost.
- **Mật độ:** công cụ dày dữ liệu dùng `data-density="compact"`; landing và onboarding dùng thoáng.
- **Responsive:** dưới 760px sidebar thành thanh nav cuộn ngang, lưới một cột; bảng cuộn trong khung; dùng `minmax(0, 1fr)` cho cột lưới chứa bảng.

## Chuyển động và tương tác

Xem `references/states-and-motion.md`. Tóm tắt: 140ms ease-out cho hover/active, 240ms cho panel; chỉ animate opacity, transform, background-color; tôn trọng `prefers-reduced-motion`; focus là vòng 2px (`--ring`) trên `:focus-visible`.

## Biểu đồ

Chart yên tĩnh: không đổ gradient dưới đường, không nét dày, không 3D, không cầu vồng. Đường mượt 1.5px, lưới ngang 4-6% trắng, nhãn trục mono text-3, tooltip là card nhỏ surface-3. Hơn 3 series thì một series chính đậm, còn lại mờ.

## Checklist cuối

- [ ] Không emoji; mọi icon cùng một bộ SVG, cùng độ dày nét
- [ ] Không màu nào chói hơn màu ngữ nghĩa; không glow, không chữ gradient
- [ ] Chỉ dùng spacing, bo góc, cỡ chữ trong thang; không hex thô trong component
- [ ] Hai độ đậm; tiêu đề hai tông; metadata mono; số canh phải
- [ ] Viền 1px ~6% trắng; chiều sâu bằng độ sáng
- [ ] Có hover, focus-visible, active, disabled, loading, empty, lỗi
- [ ] Tương phản đạt (`check_contrast.py`); sáng và tối đều đẹp
- [ ] Chạy tốt ở 375px và 1440px, không tràn ngang
- [ ] `audit_ui.py` báo 0 lỗi; đã qua vòng review ảnh

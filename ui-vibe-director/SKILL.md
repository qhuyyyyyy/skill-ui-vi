---
name: ui-vibe-director
description: Điểm vào duy nhất để làm giao diện đẹp như designer cho vibe coding. Dùng khi người dùng nhờ build, làm, thiết kế, redesign hoặc làm đẹp bất kỳ app, web, dashboard, landing page, tool, công cụ desktop, hoặc nói "UI", "giao diện", "đẹp như designer", "xịn", "premium", "tối giản", "vibe coding", hoặc chê UI xấu, rẻ tiền, như AI làm. Điều phối các skill minimal-ui-design, svg-icon-system, ui-design-audit và ui-review-loop: chốt brief, chọn công thức, dựng nền, build, kiểm tự động và chụp ảnh review trước khi báo xong.
---

# Đạo diễn UI cho vibe coding

Mục tiêu: người dùng chỉ nói "làm cho tôi app X", bạn giao lại một giao diện trông như một product designer senior làm, không phải đồ "AI sinh". Skill này là **đường đi từ đầu đến cuối**; các skill khác là công cụ.

**Hợp đồng:** không báo "xong" khi chưa chạy kiểm tự động (bước 6). Không hỏi dồn; không giải thích dài; giao sản phẩm chạy được.

## Bước 0 - Brief 60 giây

Tự điền bảng này từ yêu cầu. Chỉ hỏi người dùng khi thiếu thông tin **chặn việc làm** (tối đa 3 câu, hỏi một lần). Còn lại ghi một dòng `Giả định: ...` rồi làm.

| Mục | Mặc định nếu không nói |
|---|---|
| Sản phẩm là gì, ai dùng, làm gì nhiều nhất | suy ra từ yêu cầu |
| Hành động chính của mỗi màn hình | một hành động duy nhất |
| Nền tảng | web (HTML đơn file); tool Windows/Python: xem `minimal-ui-design/references/platforms.md` |
| Mật độ | công cụ/dashboard: dày; landing/onboarding: thoáng |
| Giao diện | tối, có nút đổi sáng/tối (`data-theme="auto"`) |
| Ngôn ngữ chữ trong UI | cùng ngôn ngữ người dùng đang viết |
| Màu thương hiệu | không có: dùng trung tính (xem mục "màu thương hiệu" trong `minimal-ui-design`) |

## Bước 1 - Chọn công thức, chốt cấu trúc

1. Đọc `references/app-recipes.md`, chọn công thức gần nhất (dashboard, công cụ tiện ích, admin/CRUD, landing, cài đặt, đăng nhập/onboarding, di động, chat/AI).
2. Viết danh sách màn hình và với **mỗi màn hình** một thứ bậc 3 cấp: (1) điều người dùng phải thấy trong 2 giây, (2) hành động chính, (3) thông tin phụ. Viết trước khi viết markup.

## Bước 2 - Dựng nền (không tự bịa)

- Copy `minimal-ui-design/assets/tokens.css` và `components.css` vào dự án.
- Dựng sprite icon: `python svg-icon-system/scripts/build_sprite.py svg-icon-system/assets/icons -o build` (thêm `--react` nếu dùng React), chèn sprite một lần.
- Stack mặc định: **một file HTML + CSS thuần** cho tool và demo; React + Vite + Tailwind chỉ khi dự án đã có hoặc người dùng yêu cầu (map token: `minimal-ui-design/references/design-tokens.md`).
- Đọc `minimal-ui-design/assets/reference-data-app.html` một lần: đó là mẫu đầy đủ (bảng, drawer, modal, toast, loading, empty) dùng đúng các class.

## Bước 3 - Build khung bằng dữ liệu thật

- Không `lorem ipsum`, không "Item 1". Dùng tên, số, ngày, đơn vị thực tế, có cái dài cái ngắn để lộ lỗi bố cục.
- Bố cục trước, trang trí sau: dựng ở 1440px và 375px ngay từ đầu (`minimal-ui-design/references/layouts.md`).
- Mỗi màn hình đúng một hành động chính (nút `btn-primary`).

## Bước 4 - Component, icon, trạng thái

- Dùng class trong `components.css`; thiếu thì thêm theo cùng ngôn ngữ (`minimal-ui-design/references/components-extended.md`), không viết kiểu riêng.
- Icon từ sprite, không emoji, không thêm thư viện icon.
- Làm đủ trạng thái cho mọi thứ tương tác: hover, focus-visible, active, disabled, loading, empty, lỗi (`minimal-ui-design/references/states-and-motion.md`).
- Chữ trong UI theo `minimal-ui-design/references/copywriting.md`.

## Bước 5 - Tỉa (polish)

Làm đúng thứ tự: căn lề và nhịp spacing trên lưới 4px; bỏ viền/hộp thừa; giảm tương phản của thứ phụ; giảm cỡ chữ của thứ phụ; kiểm độ dài dòng (<= 70 ký tự cho đoạn văn); kiểm số canh phải, mono, tabular.

## Bước 6 - Kiểm (bắt buộc)

```bash
python ui-design-audit/scripts/audit_ui.py <thư-mục-hoặc-file> --lang vi     # phải 0 lỗi
python ui-design-audit/scripts/check_contrast.py <tokens.css> --lang vi      # khi có sửa màu
python ui-review-loop/scripts/screenshot.py <file.html>                      # rồi chấm theo ui-review-loop
```

Sửa hết lỗi; cảnh báo còn lại chỉ giữ khi có lý do. Chạy vòng review ảnh ít nhất 1 vòng (tối đa 3). Không có trình duyệt thì dùng bản chấm thủ công trong `ui-review-loop`.

## Bước 7 - Báo cáo (ngắn)

Ba dòng: đã làm gì (màn hình nào), giả định đã dùng, cách chạy/mở. Một dòng giới hạn còn lại nếu có (ví dụ phần chưa kiểm trên thiết bị thật). Không khen sản phẩm của mình.

## 12 luật vàng (khác biệt giữa "designer làm" và "AI sinh")

1. **Tiết chế**: phân vân thì bỏ bớt, rồi giảm tương phản, rồi giảm cỡ chữ.
2. **Thứ bậc bằng cỡ chữ, độ sáng, khoảng cách**; không bằng độ đậm hay màu chói.
3. **Một màu nhấn**, chỉ khi có ý nghĩa; 95% màn hình là trung tính.
4. **Viền 1px mờ thay cho bóng**; chiều sâu bằng bậc sáng.
5. **Nhịp spacing đều** (4/8/12/16/20/24/32/48/64); khoảng cách đều thắng bố cục "sáng tạo".
6. **Ít hộp hơn**: không card lồng card; ưu tiên khoảng trắng hơn đường kẻ.
7. **Dữ liệu thật**; số có đơn vị và so sánh; chữ thường câu, điềm đạm.
8. **Căn lề nghiêm**: mọi thứ thuộc một cột canh thẳng; số canh phải.
9. **Metadata dạng mono** (đường dẫn, số đếm, mốc thời gian, nhãn mục).
10. **Một bộ icon**, một độ dày nét; không emoji.
11. **Đủ trạng thái**: loading, empty, lỗi đẹp ngang trạng thái bình thường.
12. **Không trang trí**: không glow, chữ gradient, animation cho vui, kính mờ lạm dụng.

## Lỗi "AI làm" thường gặp và cách sửa

| Dấu hiệu | Sửa |
|---|---|
| Gradient tím/xanh, glow, chữ gradient | nền graphite, màu token, viền 1px |
| Emoji làm icon, tiêu đề đầy emoji | icon SVG trong sprite, bỏ emoji |
| Mọi thứ nằm trong card bo lớn có bóng | bỏ bớt card, viền 1px, bo 14 |
| Chữ đậm 700, IN HOA giãn chữ | 400/500, chữ thường câu, nhãn mono |
| Dashboard 4 ô số to + biểu đồ tròn rỗng | ưu tiên bảng/danh sách có mật độ thông tin |
| "Welcome back!" + dấu chấm than | tiêu đề ngữ cảnh (tên dự án, khoảng thời gian) |
| Nút nào cũng màu nổi | một nút chính; còn lại trung tính hoặc ghost |
| Lorem ipsum, "Item 1" | dữ liệu thực tế |
| Thiếu trạng thái rỗng/lỗi/loading | thêm theo `states-and-motion.md` |
| Responsive hỏng (tràn ngang ở 375px) | `minmax(0, 1fr)`, bảng cuộn trong khung, chạy `screenshot.py` |

## Chọn skill nào khi nào

| Việc | Skill |
|---|---|
| Làm mới hoặc làm đẹp cả giao diện | `ui-vibe-director` (file này) |
| Token, component, bố cục, chữ, trạng thái | `minimal-ui-design` |
| Cần icon, vẽ icon mới | `svg-icon-system` |
| Dọn UI cũ khỏi neon/emoji/glow | `ui-design-audit` |
| Kiểm bằng ảnh chụp, chấm điểm, sửa vòng lặp | `ui-review-loop` |

## Dự án có sẵn (retrofit)

Đừng viết lại tất cả. (1) Chạy audit để có bản đồ lỗi. (2) Thêm `tokens.css`, thay màu/bo/spacing dần bằng biến. (3) Thay emoji bằng icon sprite. (4) Thay component từng cái bằng class của `components.css`. (5) Chạy lại audit và vòng review ảnh sau mỗi cụm thay đổi.

## Khi người dùng đưa ảnh tham khảo

Rút ra **cấu trúc và nhịp** (lưới, mật độ, thứ bậc), không sao chép màu hay đồ họa lòe loẹt. Dịch sang token. Nói rõ phần nào đã bỏ vì trái luật (ví dụ glow, emoji).

## Định nghĩa "xong"

- [ ] Mọi màn hình có thứ bậc rõ và đúng một hành động chính
- [ ] Chỉ dùng token và class của hệ; không mã hex thô trong component
- [ ] Đủ hover, focus-visible, active, disabled, loading, empty, lỗi
- [ ] Chạy tốt ở 375px và 1440px; sáng và tối; không tràn ngang
- [ ] `audit_ui.py` 0 lỗi; `check_contrast.py` đạt; đã qua >= 1 vòng review ảnh
- [ ] Chữ trong UI điềm đạm, cụ thể, không dấu chấm than

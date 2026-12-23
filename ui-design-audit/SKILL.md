---
name: ui-design-audit
description: Kiểm tra và sửa code UI (HTML, CSS, JSX, TSX, Vue, Svelte, Tailwind) để loại bỏ dấu hiệu "đồ AI rẻ tiền" - màu neon, gradient tím, glow, chữ gradient, emoji làm icon, font quá đậm, dấu chấm than, kính mờ quá đà, animation trang trí - và phát hiện lệch khỏi hệ thiết kế (màu viết cứng, spacing lệch thang, thiếu focus, thiếu alt, tương phản kém). Dùng khi người dùng nhờ review, chê, dọn dẹp, bỏ neon, "làm tối giản", "check UI có lòe loẹt không", và luôn chạy trên code front-end vừa viết bằng minimal-ui-design trước khi giao.
---

# Kiểm tra thiết kế UI (v2)

Bộ lint tự động cộng với bước review thủ công. Script bắt lỗi cơ học; bạn đánh giá thứ bậc và bố cục (và dùng `ui-review-loop` để nhìn ảnh chụp).

## Chạy

```bash
python scripts/audit_ui.py <file-hoặc-thư-mục> [thêm đường dẫn] [--json] [--lang vi|en] [--fail-on warn]
python scripts/check_contrast.py <tokens.css> [--lang vi|en]
```

- Thoát mã 1 khi có **lỗi** (hoặc cảnh báo nếu đặt `--fail-on warn`). Quét `.html .css .scss .jsx .tsx .js .ts .vue .svelte .md`; bỏ qua `node_modules`, `dist`, `build`...
- Ngôn ngữ thông báo: `--lang` hoặc biến môi trường `UI_AUDIT_LANG` (`vi` hoặc `en`).

## Script bắt những gì

| Mức | Luật | Lý do |
|---|---|---|
| lỗi | `emoji` | dùng icon SVG |
| lỗi | `gradient-text` (`background-clip: text`, `bg-clip-text`) | dấu hiệu "AI slop" điển hình |
| lỗi | `text-shadow` | glow trên chữ |
| cảnh báo | `neon` (bão hòa > 70% ở độ sáng giữa; chart 60%) | neon |
| cảnh báo | `purple` (tím/violet/indigo bão hòa > 35%) | bảng màu mặc định của AI |
| cảnh báo | `glow` (box-shadow/drop-shadow có màu hoặc blur >= 24px không phải đen) | glow |
| cảnh báo | `heavy-weight` (700+) | chữ quá nặng |
| cảnh báo | `tailwind-neon` (`purple/violet/fuchsia/pink/indigo-300..600`) | neon qua utility |
| cảnh báo | `decorative-motion` (`animate-pulse/bounce/ping/spin`) | chuyển động trang trí |
| cảnh báo | `hype-copy` (`!!` hoặc chấm than trong tiêu đề) | văn hô hào |
| cảnh báo | `shouty-label` (IN HOA + giãn chữ) | nhãn "hét" |
| cảnh báo | `glass-overload` (> 2 backdrop-filter) | kính mờ quá đà |
| cảnh báo | `no-focus-style` (`outline: none` không có kiểu focus thay) | hỏng điều hướng bàn phím |
| cảnh báo | `no-focus-visible` (có nút/link nhưng không có `:focus-visible`) | thiếu focus |
| cảnh báo | `img-alt` (`<img>` thiếu `alt`) | tiếp cận |
| cảnh báo | `lorem` (lorem ipsum) | nội dung giả |
| thông tin | `pure-bw` (đen/trắng tuyệt đối) | dùng token graphite |
| thông tin | `transition-all` | animate mọi thuộc tính |
| thông tin | `important` (> 5 chỗ `!important`) | độ ưu tiên selector lộn xộn |
| thông tin | `reduced-motion` (có chuyển động, thiếu `prefers-reduced-motion`) | tôn trọng người dùng |
| thông tin | `hardcoded-color` (hex trong khai báo màu, ngoài token) | dùng `var(--token)` |
| thông tin | `off-scale-spacing`, `off-scale-radius` | lệch thang spacing/bo góc |
| thông tin | `type-scale` (> 8 cỡ chữ) | lệch thang chữ |

Các dòng khai báo `--chart-*` được nới bảng màu nhưng vẫn dưới 60% bão hòa. Mức "thông tin" là gợi ý, không chặn.

## Kiểm tương phản

`check_contrast.py` đọc `tokens.css` (theme tối và `[data-theme="light"]`) và in tỉ lệ tương phản WCAG cho từng cặp. Yêu cầu: text-1 >= 7, text-2 >= 4.5, màu ngữ nghĩa (positive/negative/caution) >= 4.5 trên surface-1 và surface-2, text-3 >= 3 (chỉ cho metadata; dưới 4.5 báo `NOTE`). Thoát mã 1 nếu có cặp hỏng. Chạy mỗi khi đổi màu hoặc thêm `--accent`.

## Quy trình sửa

1. Chạy `audit_ui.py`, sửa hết **lỗi** trước, rồi **cảnh báo**.
2. Thay emoji bằng icon từ `svg-icon-system`.
3. Thay màu chói/hex thô bằng token từ `minimal-ui-design/assets/tokens.css`.
4. Bỏ glow, chữ gradient, độ đậm nặng; viết lại nội dung điềm đạm.
5. Thêm `:focus-visible`, `alt`, `prefers-reduced-motion` nếu thiếu.
6. Chạy lại đến khi 0 lỗi; cảnh báo còn lại chỉ giữ khi có lý do (ghi vào báo cáo).
7. Review thủ công và vòng ảnh (`ui-review-loop`): có một điểm nhấn rõ ràng không? Spacing và bo góc nằm trong thang chưa? Đủ trạng thái chưa?

## Cách báo cáo cho người dùng

Mở đầu bằng kết luận (số lỗi/cảnh báo trước và sau), rồi 3 sửa đổi tác động lớn nhất kèm đoạn code trước/sau. Giữ ngắn gọn.

## Giới hạn

Audit dựa trên mẫu chữ (regex): bắt tốt lỗi cú pháp thiết kế (emoji, glow, gradient chữ, màu chói), **không** đánh giá được bố cục xấu, mất cân đối, hay thứ bậc kém. Phần đó dùng vòng review ảnh của `ui-review-loop`. Một số file lớn hoặc đã minify có thể báo thiếu hoặc thừa; chỉ quét mã nguồn.

# Công thức component (tối; biến CSS từ tokens.css)

## Khung app
Bo 20, viền 1px, `background: var(--surface-1)`, sidebar 256px + main. Nền bên ngoài khung là gradient radial graphite.

## Đầu sidebar
Logo đơn sắc (16px) + tên sản phẩm 14/500, icon thu gọn panel bên phải (text-3). Không badge, không chuông.

## Ô tìm kiếm
Cao 40, bo 10, surface-2, viền 1px, icon kính lúp line (text-3), placeholder text-3, hai keycap bên phải.

## Keycap
Cao 20, rộng tối thiểu 20, bo 6, surface-3, viền 1px, mono 11px, text-2.

## Nav
Nhãn mục: mono 12px text-3, margin 24px 0 8px. Item: cao 36, bo 10, padding 0 10px, icon 18px text-3, chữ 14/500 text-2. Hover: surface-2 + text-1. Đang chọn: surface-3, viền, vệt sáng trên, icon và chữ text-1. Phía cuối: số đếm mono (text-3) hoặc chevron-down (14px).

## Stat card
```
[nhãn 13 text-2]                      [minh họa vật thể tùy chọn, bên phải]
[giá trị 32/36 text-1, tabular, -0.02em]
[delta mono 12, màu ngữ nghĩa]  [ngữ cảnh mono 12 text-3: "vs last month"]
```

## Chart card
Nhãn + giá trị + delta ở trên trái, bộ chọn khoảng thời gian trung tính ở trên phải. Lưới `var(--border)`, nhãn trục y mono 11 text-3. Đường 1.5px, đầu tròn, series `--chart-1..5`. Phản chiếu tùy chọn: cùng các đường lật qua đường nền, nét trắng 10-18% opacity, mask mờ dần theo chiều dọc.

## Badge
Cao 20, bo 6, mono 11, surface-3, text-2, viền 1px. Biến thể ngữ nghĩa chỉ đổi màu chữ và nền pha 8%.

## Mục trong danh sách Plans
Chấm 6px (`--chart-n` dịu), tên 13 text-2, số mono text-3 canh phải.

## Minh họa: thẻ kính đen (SVG)
Vẽ vật thể, không dùng emoji. Hình chữ nhật bo xoay -8 độ, gradient xám dọc (`#2c2c2c` đến `#0d0d0d`), viền trong 1px trắng 12%, vệt sáng chéo nhẹ, chip nhỏ, số dạng chấm, thẻ thứ hai phía sau 60% opacity, bóng đen mềm. Không màu.

```html
<svg viewBox="0 0 160 110" width="160" height="110" aria-hidden="true">
  <defs>
    <linearGradient id="gc" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#2c2c2c"/><stop offset="1" stop-color="#0d0d0d"/>
    </linearGradient>
    <linearGradient id="gh" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#fff" stop-opacity=".10"/><stop offset=".5" stop-color="#fff" stop-opacity="0"/>
    </linearGradient>
  </defs>
  <g transform="rotate(-8 80 55)">
    <rect x="34" y="16" width="104" height="66" rx="10" fill="url(#gc)" opacity=".6"/>
    <rect x="22" y="28" width="104" height="66" rx="10" fill="url(#gc)" stroke="#fff" stroke-opacity=".12"/>
    <rect x="22" y="28" width="104" height="66" rx="10" fill="url(#gh)"/>
    <rect x="32" y="44" width="16" height="12" rx="3" fill="#9a9a9a" opacity=".8"/>
    <path d="M34 78h8M46 78h8M58 78h8" stroke="#8a8a8a" stroke-width="2" stroke-linecap="round"/>
  </g>
</svg>
```



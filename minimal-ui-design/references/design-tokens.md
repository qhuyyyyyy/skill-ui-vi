# Design tokens

`assets/tokens.css` là nguồn chuẩn. Không viết mã hex thô trong component; mọi giá trị đi qua biến.

## Map sang Tailwind

```js
// tailwind.config.js
theme: { extend: {
  colors: {
    bg: 'var(--bg)', s1: 'var(--surface-1)', s2: 'var(--surface-2)', s3: 'var(--surface-3)',
    line: 'var(--border)', 'line-strong': 'var(--border-strong)',
    t1: 'var(--text-1)', t2: 'var(--text-2)', t3: 'var(--text-3)',
    pos: 'var(--positive)', neg: 'var(--negative)', cau: 'var(--caution)',
    accent: 'var(--accent)', 'accent-fg': 'var(--accent-fg)'
  },
  fontFamily: { sans: ['var(--font-sans)'], mono: ['var(--font-mono)'] },
  borderRadius: { sm: '6px', md: '10px', lg: '14px', xl: '20px' },
  fontSize: { meta: ['11px','16px'], label: ['12px','16px'], sm: ['13px','20px'], base: ['14px','20px'],
              lead: ['16px','24px'], h2: ['22px','28px'], display: ['32px','36px'] },
  transitionDuration: { fast: '140ms', panel: '240ms' }
}}
```

Dùng `border-line`, `bg-s2`, `text-t2`, `bg-accent text-accent-fg`... Import `tokens.css` một lần ở entry (`import './tokens.css'`), đặt `data-theme="auto"` trên `<html>`.

## Map sang shadcn/ui

Nếu dự án dùng shadcn/ui, ánh xạ biến của nó vào token thay vì dùng màu mặc định:

```css
:root {
  --background: var(--bg);           --foreground: var(--text-1);
  --card: var(--surface-2);          --card-foreground: var(--text-1);
  --popover: var(--surface-2);       --popover-foreground: var(--text-1);
  --primary: var(--accent);          --primary-foreground: var(--accent-fg);
  --secondary: var(--surface-3);     --secondary-foreground: var(--text-1);
  --muted: var(--surface-3);         --muted-foreground: var(--text-2);
  --accent: var(--surface-3);        --accent-foreground: var(--text-1);   /* xung đột tên: xem ghi chú */
  --destructive: var(--negative);
  --border: var(--border);           --input: var(--border-strong);        --ring: var(--text-3);
  --radius: 10px;
}
```

Ghi chú: shadcn dùng tên `--accent` cho màu hover, trùng với `--accent` của hệ này. Khi gộp, đổi tên token của hệ này thành `--brand` / `--brand-fg` (đổi trong `tokens.css` và `components.css`), hoặc đổi biến shadcn. Chọn một cách và giữ nhất quán.

## Chuyển theme

```js
// system | dark | light
const set = (m) => { document.documentElement.dataset.theme = m === 'system' ? 'auto' : m; localStorage.setItem('theme', m); };
set(localStorage.getItem('theme') || 'system');
```

`data-theme="auto"` theo hệ điều hành (chỉ nhận sáng khi hệ điều hành đang sáng; mặc định tối). Nút đổi nên là `btn-icon btn-ghost` với icon `sun`/`moon` và `aria-label`.

## Giao diện sáng

Giữ nguyên quan hệ độ sáng: viền 7-12% đen, mỗi bậc surface lệch 3-4% độ sáng, chữ đậm hơn bản tối để đạt tương phản. Giá trị sáng đã kiểm: text-2 `#5c5c5c`, text-3 `#767676`, positive `#16794a`, negative `#c4483d`, caution `#8f6a1a`. Chạy `check_contrast.py` sau mỗi thay đổi.

## Font

Tải Inter và Geist Mono (hoặc JetBrains Mono) dạng `woff2` với `font-display: swap`; luôn giữ font hệ thống dự phòng trong `tokens.css`. Kiểm glyph tiếng Việt nếu giao diện tiếng Việt. Chạy offline: tự host font, không CDN.

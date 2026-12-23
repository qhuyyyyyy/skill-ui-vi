# Bộ skill UI tiếng Việt cho vibe coding

Mình làm bộ này vì một chuyện lặp lại hoài: nhờ AI dựng giao diện thì mười lần hết chín nó trả về nền tím neon, chữ gradient phát sáng, emoji làm icon, card bo góc to đùng có bóng đổ. Nhìn là biết máy làm, và nhìn rẻ tiền. Sửa tay từng chỗ thì mất thời gian hơn tự viết.

Bộ skill này là cách mình dạy AI làm khác đi. Thay vì dặn miệng "làm đẹp vào", mình đưa cho nó một hệ thống có sẵn: token màu graphite, viền 1px thay bóng đổ, một bộ icon line vẽ cùng độ dày nét, chữ hai tông đậm nhạt, và một quy trình bắt buộc phải chạy kiểm tra rồi chụp ảnh tự xem trước khi báo xong. AI đọc skill, làm theo từng bước, giao ra giao diện trông như người làm sản phẩm thật.

## Demo

`demo/index.html` là "Sổ Crypto", một trang theo dõi giá crypto dựng bằng chính bộ skill này, một file HTML duy nhất, mở lên là chạy. Có bảng giá 10 coin (BTC, ETH, SOL, BNB, XRP, ADA, DOGE, LINK, AVAX, DOT) kèm giá quy đổi sang đồng, biến động 24h và 7 ngày, vốn hóa và khối lượng; tìm kiếm, lọc theo dõi/tăng/giảm, bấm tiêu đề cột để sắp xếp, gắn sao theo dõi. Bấm vào một coin mở chi tiết với biểu đồ 24h/7 ngày/30 ngày và ô quy đổi coin sang USD. Ngoài ra còn có mục danh mục tự tính giá trị và lãi/lỗ theo giá mua bạn nhập, mục cảnh báo giá chạm mốc, sáng/tối, và chạy được ở màn hình 375px.

Giá lấy trực tiếp từ API công khai của Binance khi có mạng. Không tải được thì trang dùng giá mẫu chụp sẵn và ghi rõ thời điểm chụp ngay trên trang, không giả vờ là giá trực tiếp. Biểu đồ cũng vậy: lấy nến thật từ Binance, lỗi thì vẽ đường minh họa và ghi rõ là minh họa. Vốn hóa là ước tính từ nguồn cung lưu hành gần đúng, giá đồng quy đổi tạm tính theo 26.350 ₫/USD. Danh mục, cảnh báo và danh sách theo dõi chỉ lưu trong trình duyệt của bạn. Đây là demo giao diện, không phải lời khuyên đầu tư.

Xem trực tiếp trên GitHub Pages: [demo](demo/) — nếu link chưa mở được thì tải repo về và mở `demo/index.html` bằng trình duyệt.

![Sổ Crypto, bảng giá coin giao diện tối](docs/screenshots/demo-desktop-dark.png)

![Chi tiết Bitcoin với biểu đồ giá](docs/screenshots/demo-drawer.png)

| Giao diện sáng | Điện thoại 375px |
|---|---|
| ![Demo giao diện sáng](docs/screenshots/demo-desktop-light.png) | ![Demo trên điện thoại](docs/screenshots/demo-mobile.png) |

Trong gói còn có hai trang mẫu nữa ở `minimal-ui-design/assets/reference-data-app.html` và `reference-dashboard.html` nếu muốn xem thêm cách dùng component.

## Có gì trong gói

| Skill | Làm gì | Khi nào AI dùng |
|---|---|---|
| `ui-vibe-director` | Điểm vào duy nhất: chốt brief, chọn công thức bố cục, dựng nền, build, kiểm, báo cáo | Khi nhờ làm mới, redesign hoặc làm đẹp một app, web, tool |
| `minimal-ui-design` | Token, thư viện component CSS, bố cục, trạng thái, cách viết chữ trong UI, quy đổi sang Tailwind, Tkinter, Electron, di động | Khi viết hoặc sửa giao diện |
| `svg-icon-system` | 63 icon line cùng một độ dày nét, script dựng sprite hoặc component React | Khi cần icon, thay cho emoji |
| `ui-design-audit` | Script bắt neon, emoji, glow, lệch hệ và kiểm độ tương phản | Trước khi giao, hoặc khi giao diện trông "như AI làm" |
| `ui-review-loop` | Chụp ảnh nhiều kích thước và theme, chấm theo thang điểm, sửa theo vòng lặp | Sau khi build xong |

## Cài đặt

Chọn một cách tùy công cụ bạn dùng.

**Claude Code:** chép 5 thư mục skill vào `~/.claude/skills/` để dùng chung, hoặc `.claude/skills/` trong từng dự án. Mỗi thư mục đã có sẵn `SKILL.md`.

**Claude.ai (Skills):** nén từng thư mục skill thành một file `.zip`, ví dụ `zip -r ui-vibe-director.zip ui-vibe-director`, rồi tải lên mục Skills trong phần cài đặt. Tên menu có thể khác nhau theo phiên bản.

**Cursor, Windsurf, opencode, Copilot và các công cụ khác:** chép cả gói vào dự án. Đầu mỗi yêu cầu thêm một câu: "Đọc `ui-vibe-director/SKILL.md` và làm đúng từng bước." Có sẵn prompt mẫu trong `ui-vibe-director/references/prompt-starters.md`.

## Dùng ngay

Copy đoạn này, thay phần trong ngoặc vuông:

```
Dùng skill ui-vibe-director. Làm [mô tả app: ai dùng, làm gì].
Màn hình cần có: [danh sách]. Ngôn ngữ giao diện: tiếng Việt.
Chạy audit và chụp ảnh review trước khi báo xong.
```

Quy trình bên trong skill: brief 60 giây, chọn công thức theo loại app, dựng nền bằng token và component có sẵn, build bằng dữ liệu thật thay vì chữ mẫu, làm đủ trạng thái loading/rỗng/lỗi, tỉa lại khoảng cách và thứ bậc, rồi kiểm bằng script và ảnh chụp. Chưa qua bước kiểm thì chưa được báo xong, đó là luật cứng trong skill.

## Lệnh kiểm

```bash
python ui-design-audit/scripts/audit_ui.py <dự-án> --lang vi
python ui-design-audit/scripts/check_contrast.py minimal-ui-design/assets/tokens.css --lang vi
python ui-review-loop/scripts/screenshot.py index.html --out shots
python svg-icon-system/scripts/build_sprite.py svg-icon-system/assets/icons -o build --preview --react
```

Lệnh chụp ảnh cần Playwright và Chromium: `pip install playwright && playwright install chromium`.

Demo trong repo này đã chạy qua hai lệnh đầu: audit 0 lỗi, 0 cảnh báo (còn 4 dòng info về spacing lệch thang nằm trong chính `components.css` của gói), kiểm tương phản đạt mọi cặp bắt buộc ở cả sáng và tối.

## Cấu trúc thư mục

```
ui-vibe-director/     SKILL.md, references/{app-recipes, prompt-starters}.md
minimal-ui-design/    SKILL.md, assets/{tokens.css, components.css, reference-*.html, tk_theme.py},
                      references/{components, components-extended, layouts, states-and-motion,
                                  copywriting, platforms, design-tokens, before-after}.md
svg-icon-system/      SKILL.md, references/icon-grammar.md, scripts/build_sprite.py, assets/icons/*.svg (63)
ui-design-audit/      SKILL.md, scripts/{audit_ui.py, check_contrast.py}
ui-review-loop/       SKILL.md, scripts/screenshot.py
demo/                 index.html — Sổ Crypto, demo web crypto dựng bằng bộ skill này
docs/screenshots/     ảnh chụp demo
```

## Giới hạn đã biết

Nói thẳng để khỏi kỳ vọng sai:

- Audit dựa trên regex nên chỉ bắt được lỗi cú pháp thiết kế như neon, emoji, glow, chữ quá đậm. Nó không đánh giá được bố cục có hợp lý hay không, phần đó phải nhìn ảnh chụp bằng `ui-review-loop`.
- `screenshot.py` cần cài Playwright và Chromium, không có sẵn trong gói.
- `tk_theme.py` viết theo mẫu đã dùng trong tool Windows nhưng chưa chạy thử trên Windows trong gói này. Thử trên máy của bạn trước khi dựa vào nó.
- Phong cách graphite tiết chế không hợp mọi thương hiệu. Màu thương hiệu thêm được qua hai biến `--accent` và `--accent-fg`, nhưng kiểu nhiều màu sắc, minh họa sặc sỡ thì nằm ngoài phạm vi bộ này.
- Font Inter và Geist không đi kèm gói, có font hệ thống dự phòng. Cần chạy offline đúng font thì tự host.
- Icon do bộ này tự vẽ cho đúng phong cách. Trước khi dùng cho sản phẩm thương mại, xem qua bằng `build_sprite.py --preview`.

## Tác giả

Huy Dev — [huy-dev-vn.vercel.app](https://huy-dev-vn.vercel.app)

Gói này mình dùng hằng ngày cho các dự án của mình rồi mới đem ra chia sẻ. Thấy chỗ nào chưa ổn, cứ mở issue hoặc sửa rồi gửi lại.

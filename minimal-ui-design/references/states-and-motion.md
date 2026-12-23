# Trạng thái và chuyển động

Giao diện "như designer làm" khác giao diện "AI sinh" nhiều nhất ở các trạng thái ngoài trạng thái bình thường. Làm đủ cho mọi thành phần tương tác.

## Bảng trạng thái tương tác

| Trạng thái | Quy tắc |
|---|---|
| Mặc định | token chuẩn |
| Hover | viền sáng lên (`--text-3`) hoặc nền lên một bậc surface; chữ lên `--text-1`; 140ms |
| Focus-visible | vòng 2px `--ring`; luôn có, không bao giờ bỏ; chỉ hiện khi dùng bàn phím |
| Active (nhấn) | nền xuống một bậc hoặc độ mờ 0.8; không co/nảy |
| Disabled | độ mờ 0.45, `cursor: not-allowed`, kèm lý do ở tooltip hoặc hint khi không hiển nhiên |
| Selected | nền `--surface-3` + viền 1px (nav, hàng bảng) hoặc `aria-pressed`/`aria-selected` |
| Loading | `skeleton` khung giống nội dung thật; nút đang gửi `disabled` kèm nhãn "Đang ..." |
| Lỗi | viền `--negative` + `hint is-error` nêu việc cần làm; lỗi cả trang dùng `banner is-negative` |
| Thành công | toast ngắn, tự tắt sau 2 giây; không chặn thao tác |

## Trạng thái rỗng (empty)

Cấu trúc: icon line trong ô 40px, tiêu đề 14/500 nói rõ điều gì đang trống, một câu hướng dẫn (<= 36 ký tự mỗi dòng), **một nút hành động tiếp theo**.

| Loại | Ví dụ tiêu đề | Hành động |
|---|---|---|
| Chưa có dữ liệu | "Chưa có dự án nào" | "Tạo dự án" |
| Không có kết quả lọc | "Không tìm thấy dự án" | "Xóa bộ lọc" |
| Chưa quét/chưa chạy | "Chưa có kết quả quét" | "Quét" |
| Không có quyền | "Bạn chưa có quyền xem mục này" | "Yêu cầu quyền" |

## Đang tải (loading)

- Danh sách và bảng: 4-6 hàng `skeleton`, độ rộng khác nhau.
- Nút: giữ nguyên kích thước, đổi nhãn "Đang lưu", `disabled`.
- Tác vụ dài (quét, xuất, tải): `progress` có phần trăm thật, tên bước hiện tại, nút "Hủy". Không spinner vô định cho tác vụ có thể đo.
- Không hiện loading nếu tác vụ < 300ms (tránh nhấp nháy).

## Thông báo (toast)

- Bắt đầu tác vụ dài: toast nhỏ "Bắt đầu: tên tác vụ".
- Đang chạy: có phần trăm và nút đóng; đóng chỉ ẩn thông báo, **không hủy tác vụ**; trạng thái nhỏ cố định ở thanh dưới.
- Xong: "Hoàn tất: ..." tự tắt sau **2 giây**.
- Lỗi: màu `--negative`, **ở lại** tới khi người dùng đóng, có nút "Xem chi tiết" nếu có.
- Xếp chồng gọn, tối đa 3 cái cùng lúc.

## Xác nhận và hành động nguy hiểm

- Hành động đảo ngược được: làm ngay, kèm toast có "Hoàn tác" (5 giây).
- Hành động không đảo ngược: `modal` nêu **chính xác** điều sẽ xảy ra (số lượng, dung lượng), nút xác nhận mang tên hành động ("Xóa 12 tệp"), không "OK".
- Mục nguy hiểm không bao giờ tick sẵn; hành động hàng loạt luôn cho xem trước.

## Chuyển động

| Loại | Thời gian | Thuộc tính |
|---|---|---|
| hover, active, đổi màu | 140ms, `--ease` | `background-color`, `border-color`, `color`, `opacity` |
| panel (drawer, menu), đổi tab | 240ms, `--ease` | `transform`, `opacity` |
| modal | 140-240ms | `opacity` (và `transform` nhẹ) |
| thanh tiến độ | 240ms | `width` |

Cấm: nảy, lắc, xoay trang trí, ping/pulse, parallax, hiệu ứng gõ chữ lòe loẹt, `transition: all`. Skeleton là chuyển động duy nhất được lặp vô hạn (nhịp thở 1.4s, chỉ opacity). `prefers-reduced-motion: reduce` tắt mọi thứ (đã có trong `tokens.css`).

## Phím tắt và bàn phím

- `Esc` đóng modal, drawer, menu. `/` hoặc `Ctrl+K` đưa vào ô tìm kiếm nếu có.
- Hàng bảng bấm được có `tabindex="0"` và mở bằng `Enter`.
- Thứ tự Tab theo thứ tự đọc; không dùng `tabindex` dương.

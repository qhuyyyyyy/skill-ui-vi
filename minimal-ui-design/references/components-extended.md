# Component mở rộng (bảng, form, modal, toast...)

CSS nằm trong `assets/components.css`; xem chúng chạy trong `assets/reference-data-app.html`. Mọi component dùng token, đủ hover/focus/disabled. Thiếu component thì thêm theo cùng ngôn ngữ: viền 1px, surface bậc sáng, bo theo thang, chữ 13-14px, chuyển động 140ms.

## Bảng tra nhanh

| Cần | Class / cấu trúc | Quy tắc |
|---|---|---|
| Nút | `btn` + `btn-primary` / `btn-ghost` / `btn-danger`, cỡ `btn-sm` / `btn-lg`, `btn-icon` | một `btn-primary` mỗi view; nút chỉ icon phải có `aria-label` |
| Ô nhập | `field` > `label` + `input` + `hint` | nhãn luôn hiện (không chỉ placeholder); lỗi: `aria-invalid="true"` + `hint is-error` |
| Chọn | `select`, `check` + checkbox/radio, `switch` | công tắc có nhãn; `role="switch"` |
| Tìm kiếm | `search` > icon + `input` + `kbd` | cao 40, phím tắt hiện bằng `kbd` |
| Nhóm lựa chọn | `seg` (nút `aria-pressed`) | 2-4 lựa chọn; hơn thì dùng `select` |
| Tab | `tabs` > `tab` (`aria-selected`) | gạch dưới bằng `--accent`, không nền màu |
| Nhãn trạng thái | `badge` (+ `is-positive` / `is-caution` / `is-negative`), `dot` | chữ có nội dung thật, không chỉ màu; không pill sáng |
| Thẻ | `card`, `stat` (`.k` `.v` `.d`) | không lồng card; giá trị tabular |
| Bảng | `table-wrap` > `table` | tiêu đề mono text-3; số `num` canh phải; hàng bấm được có `tabindex="0"` |
| Danh sách | `list` > `row` | dùng cho di động hoặc nội dung ít cột |
| Hộp thoại | `backdrop` + `modal` | xem "Quản lý focus"; tối đa 1 hành động chính |
| Panel bên | `drawer` (`is-open`) | xem chi tiết nhanh; đóng bằng Esc và nút đóng |
| Thông báo | `toasts` > `toast` (`is-error`) | xong: tự tắt sau 2 giây; lỗi: ở lại, có nút đóng |
| Chú thích | `data-tip="..."` | chỉ cho icon-button; không giấu thông tin thiết yếu |
| Menu | `menu` > `button`, `hr` | 5-8 mục; hành động nguy hiểm ở cuối |
| Rỗng | `empty` > `.ico` + `h3` + `p` + nút | luôn có một hành động tiếp theo |
| Đang tải | `skeleton` | khung giống nội dung thật; không spinner xoay cho cả trang |
| Tiến độ | `progress` (`style="--p:42%"`) | có phần trăm bằng chữ khi tác vụ dài |
| Cảnh báo tại chỗ | `banner` (+ `is-caution` / `is-negative`) | một câu, nêu việc cần làm |

## Quản lý focus cho modal và drawer

1. Khi mở: lưu phần tử đang focus, chuyển focus vào phần tử đầu tiên trong hộp, khóa cuộn nền nếu cần.
2. Khi đang mở: `Tab` chỉ xoay vòng trong hộp; `Esc` đóng; bấm nền đóng modal thông thường (không đóng modal có dữ liệu chưa lưu).
3. Khi đóng: trả focus về phần tử đã lưu.
4. Gắn `role="dialog"`, `aria-modal="true"`, `aria-labelledby` trỏ tới tiêu đề.

```js
function openDialog(el) { el._prev = document.activeElement; el.classList.add('is-open'); el.querySelector('input,button,select,textarea')?.focus(); }
function closeDialog(el) { el.classList.remove('is-open'); el._prev?.focus(); }
document.addEventListener('keydown', e => { if (e.key === 'Escape') document.querySelectorAll('.is-open').forEach(closeDialog); });
```

## Form

- Một cột; nhãn trên ô nhập; khoảng cách 12-16px giữa các `field`.
- Xác thực khi rời ô hoặc khi gửi, không báo lỗi khi vừa gõ ký tự đầu. Lỗi nêu việc cần làm ("Nhập tên để tiếp tục"), không nêu lỗi kỹ thuật.
- Nút gửi cuối form, canh phải trong modal, canh trái trong trang; nút hủy là `btn-ghost`.
- Trạng thái gửi: nút `disabled` kèm nhãn "Đang lưu"; xong thì toast.

## Bảng dày dữ liệu

- Cột đầu là định danh (`strong`); cột số canh phải, mono; cột trạng thái dùng `badge`.
- Tiêu đề dính trên khi cuộn (đã có sẵn `position: sticky`).
- Chọn nhiều hàng: cột checkbox đầu 40px; thanh hành động hàng loạt hiện trong thanh công cụ khi có hàng được chọn, kèm số lượng ("3 đã chọn").
- Đường dẫn dài: cắt bằng "...", `title` giữ bản đầy đủ.
- Quá 6 cột trên màn hẹp: cuộn ngang trong `table-wrap`, hoặc đổi sang `list`.

## Thêm component mới (checklist)

1. Chỉ dùng token (màu, bo, spacing, cỡ điều khiển).
2. Có `:hover`, `:focus-visible` (hệ đã cung cấp vòng chung), `:disabled` hoặc `aria-disabled`.
3. Chuyển động <= 240ms, chỉ opacity/transform/background-color.
4. Chữ 13-14px; nhãn phụ mono 11-12px.
5. Chạy `audit_ui.py` và xem ở cả sáng và tối.

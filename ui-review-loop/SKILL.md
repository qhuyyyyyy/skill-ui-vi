---
name: ui-review-loop
description: Vòng review bằng ảnh chụp cho giao diện vừa build - chụp màn hình ở nhiều kích thước và theme, chấm điểm theo thang 20 điểm, sửa 3 lỗi lớn nhất rồi chụp lại (tối đa 3 vòng). Dùng sau khi code xong UI hoặc khi người dùng nói "xem lại UI", "UI vẫn xấu", "chấm điểm giao diện", "check responsive", "kiểm tra bản mobile/sáng/tối", và là bước bắt buộc trước khi báo xong trong ui-vibe-director. Bù cho ui-design-audit (chỉ bắt lỗi cú pháp) bằng việc nhìn thật.
---

# Vòng review bằng ảnh

`ui-design-audit` bắt lỗi cơ học; skill này **nhìn kết quả thật** và chấm. Mục tiêu: phát hiện bố cục tràn, thứ bậc mờ, spacing lệch, tương phản kém, trạng thái thiếu - những thứ regex không thấy.

## Quy trình (tối đa 3 vòng)

1. **Chụp:**
   ```bash
   python scripts/screenshot.py <file.html hoặc URL> --out shots --sizes 1440x900,1024x768,375x812 --themes dark,light
   ```
   Cài một lần: `pip install playwright && playwright install chromium`. Script in cờ `HORIZONTAL-OVERFLOW` khi trang rộng hơn khung nhìn và `JS-ERRORS` khi có lỗi JS: sửa ngay trước khi chấm.
2. **Xem từng ảnh** (mở file ảnh bằng công cụ xem ảnh của bạn). Đừng chấm khi chưa xem ảnh thật.
3. **Chấm** theo bảng bên dưới, ghi điểm và lý do ngắn.
4. **Chọn tối đa 3 lỗi** tác động lớn nhất; sửa; chụp lại. Không sửa lan man.
5. **Dừng** khi tổng >= 17/20 và không tiêu chí nào 0, hoặc sau 3 vòng (báo rõ phần còn lại).

## Thang chấm (10 tiêu chí x 0-2 điểm = 20)

| # | Tiêu chí | 2 điểm khi |
|---|---|---|
| 1 | Thứ bậc | thấy ngay điều quan trọng nhất trong 2 giây; một hành động chính nổi rõ |
| 2 | Spacing và nhịp | khoảng cách đều theo thang; không khối nào lệch vài pixel |
| 3 | Căn lề | mọi thứ thuộc một đường lề; số canh phải; tiêu đề cột thẳng với dữ liệu |
| 4 | Chữ | hai độ đậm; cỡ trong thang; không dòng quá dài; metadata mono |
| 5 | Màu và tương phản | trung tính chủ đạo, màu ngữ nghĩa tiết chế; chữ phụ vẫn đọc rõ |
| 6 | Mật độ | hợp loại ứng dụng (công cụ: dày; landing: thoáng); không trống lố hay chật |
| 7 | Component | nhất quán nút, ô nhập, badge, bảng; không kiểu lạ |
| 8 | Trạng thái | có thể thấy hover/focus/empty/loading/lỗi hợp lý (kiểm bằng thao tác) |
| 9 | Responsive | 375px không tràn ngang, bảng cuộn trong khung, nút bấm được |
| 10 | Tinh tế | không glow/emoji/gradient lạ; icon đồng bộ; sáng và tối đều ổn |

Điểm 1 = có lỗi nhỏ; 0 = hỏng rõ. Ghi tổng và 3 điểm thấp nhất.

## Cần nhìn gì ở mỗi ảnh

- **1440 tối:** thứ bậc, mật độ, căn lề tổng thể.
- **1440 sáng:** tương phản chữ phụ, viền có còn thấy, màu ngữ nghĩa.
- **375 (cả sáng và tối):** tràn ngang, nút nhỏ, bảng, chữ bị cắt, thanh nav.
- **1024:** điểm ngắt giữa chừng (sidebar, lưới thống kê).
- Phóng to một vùng khi nghi ngờ (đường viền, căn lề số).

## Kiểm thao tác (nếu dùng trình duyệt tự động)

Sau ảnh tĩnh, thử: Tab qua các phần tử (focus có hiện?), mở modal/drawer (focus vào trong, Esc đóng), bộ lọc rỗng (trạng thái rỗng), gửi form sai (lỗi hiển thị). Ghi lại bằng ảnh nếu có lỗi.

## Khi không có trình duyệt

- **Web:** chấm thủ công dựa trên code và CSS (đọc lại checklist trong `minimal-ui-design`), kiểm `audit_ui.py` và `check_contrast.py`, đồng thời nói rõ "chưa kiểm bằng ảnh".
- **Tool desktop (Tkinter):** chụp cửa sổ bằng `PIL.ImageGrab.grab(bbox=...)` trên Windows (cài `pillow`), hoặc nhờ người dùng gửi ảnh chụp màn hình; chấm theo cùng thang (bỏ tiêu chí 9 nếu không responsive).

## Báo cáo sau vòng review

```
Điểm: 18/20 (vòng 2). Thấp nhất: 6 mật độ (1), 9 responsive (1).
Đã sửa: bảng thưa -> hàng 36px; nút chính nổi hơn; tràn ngang ở 375px.
Còn lại: biểu đồ chưa kiểm ở 1024px.
```

Ngắn, có số, nêu phần còn lại. Không khen.

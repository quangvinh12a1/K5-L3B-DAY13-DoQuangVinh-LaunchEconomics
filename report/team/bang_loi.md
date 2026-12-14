# Bảng lỗi và cách khắc phục · Nhiệm vụ C

20 ca lỗi nằm trong `docs/Ngay13_Lab13_De_bai_hoc_vien.docx`. Năm loại theo Google PAIR: **Do người dùng · Hệ thống · Ngữ cảnh · Giới hạn hệ thống · Ngầm**. Gắn nhãn theo nguyên nhân gốc, không theo chỗ cần sửa.

## Hai bộ nhãn độc lập

**Lưu ý trung thực:** bài này do một người làm (không có nhóm 4 người), nên **không có người gắn nhãn thứ hai**. Cột "Nhãn người 1" là nhãn do người làm bài gắn theo câu hỏi nhận ra của từng loại. Cột "Nhãn người 2" **không phải người thứ hai**: đó là bộ nhãn tham khảo trong `docs/Lab13_Huong_dan_chi_tiet_buoi_chieu.md`, dùng để đối chiếu. Người làm bài đã đọc tài liệu hướng dẫn trước khi gắn nhãn, nên tỉ lệ trùng dưới đây không đo được độ đồng thuận giữa hai người độc lập.

Người gắn nhãn 1: Đỗ Quang Vinh · Người gắn nhãn 2: (không có; cột 2 là nhãn tham khảo của tài liệu)

| Ca | Nhãn người 1 | Nhãn người 2 | Trùng? | Nhãn thống nhất |
| --: | --- | --- | --- | --- |
| 1 | Do người dùng | Do người dùng | Có | Do người dùng |
| 2 | Hệ thống | Hệ thống | Có | Hệ thống |
| 3 | Ngữ cảnh | Ngữ cảnh | Có | Ngữ cảnh |
| 4 | Giới hạn hệ thống | Giới hạn hệ thống | Có | Giới hạn hệ thống |
| 5 | Ngầm | Ngầm | Có | Ngầm |
| 6 | Do người dùng | Do người dùng | Có | Do người dùng |
| 7 | Hệ thống | Hệ thống | Có | Hệ thống |
| 8 | Hệ thống | Hệ thống | Có | Hệ thống |
| 9 | Do người dùng | Do người dùng | Có | Do người dùng |
| 10 | Ngữ cảnh | Ngữ cảnh | Có | Ngữ cảnh |
| 11 | Giới hạn hệ thống | Giới hạn hệ thống | Có | Giới hạn hệ thống |
| 12 | Ngầm | Ngầm | Có | Ngầm |
| 13 | Giới hạn hệ thống | Giới hạn hệ thống | Có | Giới hạn hệ thống |
| 14 | Do người dùng | Do người dùng | Có | Do người dùng |
| 15 | Hệ thống | Hệ thống | Có | Hệ thống |
| 16 | Ngữ cảnh | Ngữ cảnh | Có | Ngữ cảnh |
| 17 | Ngầm | Ngầm | Có | Ngầm |
| 18 | Ngữ cảnh | Ngữ cảnh | Có | Ngữ cảnh |
| 19 | Giới hạn hệ thống | Giới hạn hệ thống | Có | Giới hạn hệ thống |
| 20 | Hệ thống | Hệ thống | Có | Hệ thống |

**Tỉ lệ đồng thuận:** 20 / 20 = 100% so với nhãn tham khảo (không phải đồng thuận giữa hai người, xem lưu ý ở trên). Phân bố: Do người dùng 4 · Hệ thống 5 · Ngữ cảnh 4 · Giới hạn hệ thống 4 · Ngầm 3.

## Quy tắc phân biệt cho các ca không trùng

Không có ca không trùng. Các ca dễ lẫn, kèm quy tắc người làm bài đã áp:

- Ca 6, 9 là **do người dùng**, không phải hệ thống: gốc lỗi là khách chọn sai mục / nhập sai mã; việc trợ lý không gợi ý thuộc cột khắc phục.
- Ca 13 là **giới hạn hệ thống**: yêu cầu ngoài phạm vi thì là giới hạn, kể cả khi trợ lý xử lý giới hạn đó kém (trả lời chung chung).
- Ca 8, 15 là **hệ thống**, không phải ngầm: sai đã lộ ra (trích dẫn sai nhìn thấy được; nhân viên bắt được). Ngầm chỉ dùng khi không ai nhận ra cho tới khi kiểm tra.
- Ca 12 là **ngầm**: kết quả đúng nhưng chi phí token D05 gấp 3 lần suốt 3 tuần không ai thấy; "sai" có thể là sai về chi phí.
- Ca 18 là **ngữ cảnh**: số tiền đúng chính sách (30.000 × 50% = 15.000 đ), chỉ giả định "khách hiểu cách tính" không khớp.

## Bảng khắc phục cho 5 ca, mỗi loại một ca

Cách phát hiện phải đo được (event, ngưỡng, tần suất). Người phụ trách là một vai trò, không ghi "cả đội".

| Ca | Loại lỗi | Phát hiện bằng gì | Khắc phục thế nào | Ai phụ trách |
| --: | --- | --- | --- | --- |
| 9 | Do người dùng | Event `input_validation_failed` (reason = ma_don_khong_hop_le, trace_id); cảnh báo khi > 2% số yêu cầu trong ngày | Nhận diện mã đơn sàn TMĐT và tra sang mã vận đơn; không tra được thì chỉ khách chỗ lấy mã vận đơn kèm ảnh mẫu, không dừng im lặng | PM trợ lý hoàn phí |
| 20 | Hệ thống | Đối soát mỗi giờ: ≥ 2 bản ghi `refund_ledger_write` ok cho cùng order_id trong 24 giờ; ngưỡng 0 ca | Khoá chống trùng (idempotency_key = order_id + loại hoàn) ở dịch vụ sổ cái; yêu cầu gửi lại trong lúc xử lý thì trả trạng thái "đang xử lý" | Kỹ sư trưởng agent |
| 18 | Ngữ cảnh | Tỉ lệ `ticket_reopened` với reason = so_tien mà kiểm tra thấy số tiền đúng, theo tuần; báo khi > 1% số ca đã đóng | Mẫu tin nhắn luôn ghi cách tính: "Phí giao 30.000 đ × 50% (trễ 24–48 giờ) = 15.000 đ" | Trưởng nhóm CSKH |
| 4 | Giới hạn hệ thống | Event `handoff_to_staff` với reason = thieu_du_lieu, đếm theo loai mỗi ngày | Giữ cách chuyển nhân viên kèm tóm tắt; đưa quoc_te ra khỏi phạm vi pilot (A3: 1,88× [simulated], 27,3% thành công) | PM trợ lý hoàn phí |
| 17 | Ngầm | Kiểm tra mẫu 100 đơn/tuần (`audit_sample_checked`) so số tiền với bảng giá hiện hành; ngưỡng > 1% đơn lệch | Xoá bộ nhớ đệm khi có bảng giá mới; ghi phiên bản bảng giá vào trace của mỗi lần tính | Kế toán trưởng |

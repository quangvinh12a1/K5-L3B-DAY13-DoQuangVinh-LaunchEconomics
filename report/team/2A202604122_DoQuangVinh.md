# Báo cáo cá nhân — DoQuangVinh-2A202604122

## 1. Thông tin thành viên

- Họ tên: Đỗ Quang Vinh
- MSSV: 2A202604122
- Email:
- Vai trong nhóm (người viết code, người kiểm số, người gắn nhãn 1, người gắn nhãn 2 kiêm giữ hồ sơ): làm cá nhân, giữ cả bốn vai (không có người gắn nhãn 2 thật)

## 2. Phần việc phụ trách

Toàn bộ nhiệm vụ A–E: `src/lab13.py`, sáu file hồ sơ trong `report/team/`, `group_report.md`, `TEAM.md`.

## 3. Đóng góp cụ thể

- Viết ba hàm A1 và `mo_hinh`; mở rộng `lab13.py` để in A2, A3, A4, B1–B4, D1, E1 trong một lần chạy.
- Điền bảng chi phí, độ nhạy; gắn nhãn 20 ca lỗi và bảng khắc phục; kế hoạch pilot; chỉ số, event, rủi ro; hồ sơ launch v0 với đề xuất Go có điều kiện.

## 4. Bằng chứng

- `cd src && python lab13.py`: in "Ba phép thử đáp án biết trước: ĐẠT", chi phí mỗi việc thành công 4.472 đ [simulated], D1 1.251 / 3.103 / 1.000 / 300 / m ≥ 299.
- `pilot_plan.yaml` đọc được bằng `yaml.safe_load`, không còn dấu `?` ngoài chú thích.

## 5. Công cụ AI đã dùng

Claude Code (Claude Opus 5.5): đọc đề, viết code `lab13.py`, soạn nháp các file hồ sơ. Mọi con số do code tính từ hai file CSV và đã đối chiếu với số mẫu trong tài liệu hướng dẫn (khớp). Bộ nhãn tham khảo trong tài liệu đã được đọc trước khi gắn nhãn, nên phần đồng thuận không phải hai người gắn độc lập (đã ghi rõ trong `bang_loi.md`).

## 6. Tự đánh giá

Phần A, B, D, E đủ và khớp đáp án đối chiếu. Phần C thiếu một bộ nhãn độc lập thật, và chưa có phiếu chấm của nhóm hội đồng vì làm một mình.

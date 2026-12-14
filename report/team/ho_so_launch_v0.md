# Hồ sơ launch v0 · Trợ lý hoàn phí LogiX-VN · Gate 2a

Một trang. Cột trạng thái chỉ nhận: **Xong, có bằng chứng · Chưa · Giả lập**. Mục nào dựa trên cột `_simulated` ghi Giả lập. Người phụ trách là một vai trò, không ghi "cả đội". Gate 2a chỉ duyệt kế hoạch pilot: không viết như thể trợ lý đã được duyệt chạy chính thức (xem quy tắc 5 trong `README.md`).

Nhóm: DoQuangVinh (làm cá nhân) · Lớp: L3B

| Mục | Con số chính | Trạng thái | Người phụ trách |
| --- | --- | --- | --- |
| 1 · Chi phí mỗi việc thành công | 4.472 đ [simulated], gấp 16,3 lần hoá đơn token chia số yêu cầu (274,7 đ); phạm vi noi_dia + hang_nang 3.414 đ, cộng cố định 40 triệu/tháng = 4.599 đ ở 45.000 yêu cầu/tháng, 5.784 đ nếu còn một nửa [simulated] | Giả lập | PM trợ lý hoàn phí |
| 2 · Ba yếu tố nhạy nhất | Số ca làm lại ±51,8% · tỉ lệ xem lại ±40,7% · lương +23,1% (khi tăng 25%); giá token chỉ ±5,6% [simulated] | Giả lập | PM trợ lý hoàn phí |
| 3 · So với nhân viên tự làm | Cả hệ thống 5.865 đ/yêu cầu = 0,49× của 12.000 đ [simulated]; noi_dia 0,22×, hang_nang 0,69×, quoc_te 1,88×, doi_tac 0,85×. **Bất lợi:** xem lại 100% thì 0,98× (1,03× nếu làm lại 15,3 phút) [simulated] | Giả lập | Giám đốc vận hành LogiX-VN |
| 4 · Chỉ số chính, chỉ số dùng, chỉ số an toàn | Trong đợt chạy thử: chính 82,83% (994/1.200) · bỏ qua gợi ý 27,12% (48/177) · mở lại 7 ngày 4,25% (51/1.200); 10 event có trace_id | Xong, có bằng chứng | Trưởng nhóm CSKH |
| 5 · Bảng lỗi và cách khắc phục | 20 ca: Do người dùng 4 · Hệ thống 5 · Ngữ cảnh 4 · Giới hạn 4 · Ngầm 3; khớp nhãn tham khảo 20/20; 5 cách khắc phục có ngưỡng đo được. Chưa có người gắn nhãn thứ hai | Xong, có bằng chứng | Kỹ sư trưởng agent |
| 6 · Pilot plan | Chia theo nhân viên 20 + 20, ngẫu nhiên phân tầng theo depot; mức chênh 6 điểm, 859/nhóm, m ≥ 299 yêu cầu/người, DE 6,96. **Bất lợi:** mức 5 điểm cần 1.251/nhóm, 40 người chỉ đạt tối đa 1.000; power ở mức 5 điểm chỉ còn 0,64; 4 luật dừng NẾU–TRONG–THÌ–KHÔNG THÌ | Xong, có bằng chứng | Giám đốc vận hành LogiX-VN |
| 7 · Rủi ro kinh tế | Làm lại gấp đôi → 6.787 đ (+51,8%); xem lại 100% → 0,98–1,03×; khối lượng giảm một nửa → +2.370 đ/việc cố định [simulated] | Giả lập | PM trợ lý hoàn phí |

**Đề xuất:** **Go có điều kiện** cho pilot chỉ loai noi_dia + hang_nang, chia theo nhân viên 20 + 20, giới hạn 2 lần chạy. Không đưa quoc_te và doi_tac vào pilot.

- Sửa khoá chống trùng và đối soát sổ cái (ca 7, 20) trước ngày bắt đầu 2026-12-21 · Kỹ sư trưởng agent · kiểm tra 2026-12-18.
- Giám đốc vận hành ký chấp nhận mức chênh 6 điểm (power 0,64 nếu tác động thật chỉ 5 điểm) · Giám đốc vận hành LogiX-VN · 2026-12-18.
- Bật đủ 10 event có trace_id; thay phút xem lại và làm lại simulated bằng phút đo thật sau tuần 1 · PM trợ lý hoàn phí · 2026-12-28.
- Có kế hoạch giảm xem lại theo bậc (xem lại 100% thì 0,98–1,03×, không tiết kiệm): mỗi lần xem lại ≤ 5 phút, giảm tỉ lệ xem lại khi sua + bo < 15% · Trưởng nhóm CSKH · 2027-01-04.

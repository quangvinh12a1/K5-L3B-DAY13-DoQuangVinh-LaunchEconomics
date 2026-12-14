# Báo cáo nhóm

Báo cáo ngắn. Số liệu chi tiết nằm trong các file hồ sơ; ở đây chỉ dẫn lại con số chính.

## 1. Thông tin nhóm

- Tên nhóm: DoQuangVinh (làm cá nhân: Đỗ Quang Vinh, 2A202604122)
- Lớp: L3B
- Thành viên: xem `TEAM.md`

## 2. Mục tiêu và cách tiếp cận

Trả lời bốn câu của Gate 2a cho trợ lý hoàn phí LogiX-VN từ mẫu 1.200 yêu cầu / 1.624 lần chạy (dữ liệu giả lập): có đáng chạy không, nhân viên có dùng không, khi hỏng thì sao, và pilot thiết kế thế nào để ra được quyết định. Mọi số tính bằng một file `src/lab13.py` chạy từ đầu đến cuối; số đã đối chiếu với số mẫu trong `docs/Lab13_Huong_dan_chi_tiet_buoi_chieu.md` (lệch 0%).

## 3. Giải pháp

- **A · Chi phí** ([bang_chi_phi.md](bang_chi_phi.md)): ba phép thử A1 ĐẠT; `mo_hinh` cộng token + tool của mọi lần chạy và phút xem lại / làm lại [simulated], chia cho số việc thành công; tách theo loại; cộng chi phí cố định cho phạm vi noi_dia + hang_nang.
- **B · Độ nhạy** ([bang_chi_phi.md](bang_chi_phi.md)): 9 kịch bản, một cặp, giới hạn số lần chạy (chi phí cả hệ thống), xem lại 100%.
- **C · Lỗi** ([bang_loi.md](bang_loi.md)): gắn nhãn 20 ca theo nguyên nhân gốc, đối chiếu nhãn tham khảo, bảng khắc phục 5 ca có ngưỡng đo được.
- **D · Pilot** ([pilot_plan.yaml](pilot_plan.yaml)): năm câu D1, chọn chia theo nhân viên 20 + 20 với mức chênh 6 điểm, bốn luật dừng.
- **E · Chỉ số và hồ sơ** ([chi_so.md](chi_so.md), [ho_so_launch_v0.md](ho_so_launch_v0.md)): ba chỉ số tính thử, 10 event có trace_id, ba dòng rủi ro kinh tế, hồ sơ bảy mục.

## 4. Kết quả

- Chi phí mỗi việc thành công 4.472 đ [simulated], gấp 16,3 lần hoá đơn token; cả hệ thống 0,49× nhân viên tự làm [simulated]. Làm lại chiếm 51,8%, xem lại 40,7% [simulated].
- noi_dia 0,22×, hang_nang 0,69×, quoc_te 1,88×, doi_tac 0,85× [simulated] → pilot chỉ noi_dia + hang_nang.
- Pilot theo nhân viên 20 + 20, 859/nhóm, m ≥ 299; power chỉ 0,64 nếu tác động thật là 5 điểm.
- Đề xuất: **Go có điều kiện**. Chưa có kết quả duyệt chéo (không tham gia buổi duyệt chéo; `phieu_cham.md` là tự soát).

## 5. Khó khăn và cách xử lý

- Lab thiết kế cho nhóm 4 người nhưng làm một mình: không có người gắn nhãn thứ hai và không có nhóm hội đồng. Đã ghi rõ giới hạn này trong `bang_loi.md` và `phieu_cham.md` thay vì điền số đồng thuận giả.
- 40 nhân viên không đủ mẫu cho mức chênh 5 điểm: chấp nhận mức 6 điểm và nêu con số bất lợi (power 0,64) trong hồ sơ.

## 6. Tổng hợp đóng góp

Chi tiết đóng góp nằm trong `TEAM.md` và `report/team/2A202604122_DoQuangVinh.md`.

## 7. Hạn chế và hướng cải thiện

- Phút xem lại / làm lại là số giả lập; phải thay bằng phút đo thật (event `staff_review_decision`, `staff_rework_completed`) sau tuần 1 của pilot.
- Nhãn lỗi chưa có đồng thuận giữa hai người độc lập; nên nhờ một bạn khác gắn lại 20 ca.

## 8. Tài liệu tham khảo

- Erol và cộng sự, *Cost-of-Pass: An Economic Framework for Evaluating Language Models*, arXiv:2504.13359.
- Google PAIR, *People + AI Guidebook*, chương "Errors + Graceful Failure".
- statsmodels, `NormalIndPower`.

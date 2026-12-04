# DANH SÁCH STAKEHOLDER VÀ MA TRẬN RACI
### Dự án MP-ERP-01 – Công ty CP Nội thất Minh Phát (giả định)

| Phiên bản | Ngày | Người soạn |
|---|---|---|
| 1.0 | 25/11/2026 | Nguyễn Anh Tuấn (BA) |

> [!NOTE]
> Tên người và thông tin trong tài liệu này là **giả định**.

## 1. Danh sách stakeholder (Stakeholder Register)

| Mã | Họ tên | Chức vụ / Bộ phận | Vai trò trong dự án | Mối quan tâm, kỳ vọng | Vấn đề hiện tại | Ảnh hưởng | Quan tâm |
|---|---|---|---|---|---|---|---|
| SH01 | Ông Trần Văn Minh | Giám đốc | **Nhà tài trợ dự án (Sponsor)**, phê duyệt phạm vi và ngân sách | Nắm được tiến độ đơn hàng và hiệu quả xưởng; chi phí hợp lý | Không có số liệu tổng hợp kịp thời | Cao | Trung bình |
| SH02 | Bà Nguyễn Thị Lan | Quản đốc xưởng | **Chủ sở hữu quy trình (Process Owner)**, xác nhận BOM và routing | Giảm thiếu NVL, biết công đoạn nào gây lỗi | Thông tin sản xuất rời rạc qua Zalo | Cao | Cao |
| SH03 | Anh Phạm Đức Hải | NV Kế hoạch sản xuất | **Key user**: lệnh sản xuất | Lập lệnh nhanh, tự tính nhu cầu NVL | Mất khoảng 2 giờ/ngày tính bằng Excel | Trung bình | Cao |
| SH04 | Chị Lê Thu Hà | Thủ kho | **Key user**: kho | Xuất nhập đúng, tồn kho khớp thực tế | Phiếu tay, cuối ngày phải nhập lại | Trung bình | Cao |
| SH05 | Anh Đỗ Văn Tùng | Tổ trưởng tổ Lắp ráp (đại diện 3 tổ trưởng) | **Key user**: ghi nhận sản lượng | Nhập liệu nhanh, không mất thời gian sản xuất | Phải nhắn Zalo, hay bị hỏi lại số liệu | Trung bình | Trung bình |
| SH06 | Chị Vũ Thị Mai | Nhân viên QC | **Key user**: ghi nhận lỗi | Thống kê lỗi theo công đoạn | Ghi sổ tay, không tổng hợp được | Thấp | Cao |
| SH07 | Anh Hoàng Minh Đức | Nhân viên Mua hàng | **Người dùng**: mua NVL | Được báo trước nhu cầu mua | Luôn bị gọi mua gấp | Thấp | Trung bình |
| SH08 | Chị Ngô Thanh Hương | Nhân viên Kinh doanh | **Người dùng**: đơn bán | Trả lời khách về tiến độ ngay | Phải gọi xuống xưởng để hỏi | Thấp | Trung bình |
| SH09 | Chị Bùi Thị Ngọc | Kế toán trưởng | **Được tham vấn**: luồng hóa đơn | Không ảnh hưởng đến MISA đang dùng | — | Trung bình | Thấp |
| SH10 | Anh Nguyễn Quang Huy | IT nội bộ | **Được tham vấn**: hạ tầng, sao lưu | Hệ thống ổn định, dễ sao lưu | — | Thấp | Trung bình |
| SH11 | 32 công nhân sản xuất | Các tổ sản xuất | **Được thông báo** | Công việc không bị xáo trộn | — | Thấp | Thấp |

## 2. Phân nhóm theo Ảnh hưởng và Quan tâm (Power/Interest Grid)

| | **Quan tâm thấp** | **Quan tâm cao** |
|---|---|---|
| **Ảnh hưởng cao** | **Giữ hài lòng (Keep satisfied):** SH01 Giám đốc, SH09 Kế toán trưởng | **Quản lý chặt (Manage closely):** SH02 Quản đốc |
| **Ảnh hưởng thấp đến trung bình** | **Theo dõi (Monitor):** SH11 Công nhân | **Thông tin đầy đủ (Keep informed):** SH03, SH04, SH05, SH06, SH07, SH08, SH10 |

## 3. Kế hoạch giao tiếp

| Nhóm | Hình thức | Tần suất | Nội dung |
|---|---|---|---|
| SH01 Sponsor | Báo cáo ngắn (email), họp phê duyệt | Cuối mỗi giai đoạn | Tiến độ, rủi ro, quyết định cần phê duyệt |
| SH02 Process Owner | Họp trực tiếp | 2 lần/tuần | Xác nhận quy trình, BOM, routing, yêu cầu |
| SH03–SH06 Key users | Phỏng vấn, workshop, UAT | Theo từng giai đoạn | Khảo sát, xác nhận URD/FRD, kiểm thử, đào tạo |
| SH07, SH08, SH10 | Email, họp ngắn | Khi cần | Thông báo thay đổi liên quan |
| SH09 | Họp ngắn | 1 lần | Xác nhận ranh giới với MISA |
| SH11 | Tổ trưởng phổ biến tại ca | Trước go-live | Thay đổi trong cách báo cáo |

## 4. Ma trận RACI theo đầu ra

R = Thực hiện (Responsible) · A = Phê duyệt (Accountable) · C = Tham vấn (Consulted) · I = Được thông báo (Informed)

| Đầu ra | BA | SH01 Giám đốc | SH02 Quản đốc | SH03 Kế hoạch | SH04 Thủ kho | SH05 Tổ trưởng | SH06 QC | SH07 Mua hàng | SH10 IT |
|---|---|---|---|---|---|---|---|---|---|
| Project Brief | R | A | C | I | I | I | I | I | I |
| Khảo sát, BPMN As-Is | R | I | A | C | C | C | C | C | – |
| BPMN To-Be, Fit-Gap | R | I | A | C | C | C | C | C | C |
| URD | R | I | A | C | C | C | C | C | – |
| FRD | R | – | A | C | C | C | C | C | C |
| Chuyển dữ liệu | R | – | A | C | C | – | – | C | C |
| Cấu hình Odoo | R | – | A | I | I | I | I | I | C |
| Module MES | R | – | A | I | – | C | C | – | C |
| UAT | R | I | A | R | R | R | R | R | – |
| Đào tạo, hướng dẫn | R | I | A | I | I | I | I | I | I |

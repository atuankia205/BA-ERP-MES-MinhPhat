# BỘ CÂU HỎI & TRẢ LỜI PHỎNG VẤN BA ERP/MES
### Dự án MP-ERP-01 – Số hóa quy trình Sản xuất & Kho (ERP/MES) trên Odoo 18

| Thông tin | Nội dung |
|---|---|
| Phạm vi dự án | Odoo 18 Community · Mô hình sản xuất nội thất gỗ MTO (*Công ty CP Nội thất Minh Phát – giả định*) |
| Vai trò | Business Analyst · ERP & MES Implementer (Nguyễn Anh Tuấn) |
| Mục đích tài liệu | Tổng hợp các tình huống nghiệp vụ, quyết định thiết kế Fit-Gap/FRD và lỗi thực tế nổi bật từ dự án để trả lời phỏng vấn vị trí BA ERP/MES |

---

## Bộ 5 câu hỏi phỏng vấn BA ERP/MES hay gặp & Cách trả lời từ dự án này

### 1. "Vì sao em tách model `Phiếu kiểm lỗi QC` khỏi `Nhật ký sản xuất` của Tổ trưởng?"
- **Trả lời:** Để đảm bảo **Single Source of Truth (`BR10`)** và tách bạch trách nhiệm nội bộ. Nếu gộp chung, lỗi sơ bộ Tổ trưởng báo và lỗi QC kiểm dễ bị cộng trùng; ngoài ra QC cần các trường đặc thù như `SL kiểm`, `Hướng xử lý (Làm lại/Hủy)` và liên kết `stock.scrap`. Tách 2 model giúp đối chiếu chéo được chênh lệch giữa hiện trường và QC qua SQL View `mes.defect.comparison`.

### 2. "Khi gặp Gap giữa yêu cầu khách hàng và Odoo chuẩn, em chọn code hay dùng SOP?"
- **Trả lời:** Em luôn ưu tiên **Config → SOP/Workaround → Custom Code** sau cùng. Ví dụ ở `R06` (Odoo không tự giảm/hủy MO khi giảm/hủy đơn bán MTO), em kiểm chứng 3 kịch bản rồi quyết định dùng **SOP phối hợp Kinh doanh – Kế hoạch** kết hợp `Next Activity` ở Giai đoạn 1 (`OQ-06`), không code để giảm rủi ro nâng cấp. Chỉ các Gap cốt lõi không có thay thế trên Community (nhật ký ca, QC, báo cáo đối chiếu) em mới viết module riêng.

### 3. "Em từng gặp lỗi thực tế nào khi cấu hình hoặc viết đặc tả cho Dev?"
- **Trả lời:** Kể ngay 3 tình huống thật từ dự án:
  1. Route MTO bị ẩn mặc định trong Odoo 18 và dấu cách thừa cột `Routes` làm import lỗi;
  2. Bẫy `AccessError` nếu đặt `state = 'draft'` trong `ir.rule` quyền Write (phải tách khóa `confirmed` vào `write()`/`unlink()`);
  3. Bug `DEF-01` lúc bấm Mở lại phiếu `confirmed` dính `required` của `is_over_mo` và Bug `DEF-02` thiếu `markupsafe.Markup` trên Chatter.

### 4. "Trong SQL View đối chiếu, vì sao em dùng 2 CTE thay vì JOIN trực tiếp?"
- **Trả lời:** Vì theo `BR05`, một ca/MO có thể có nhiều dòng nhật ký và nhiều phiếu QC. Nếu JOIN thẳng sẽ tạo tích Đề-các làm nhân đôi `SUM`. Em bắt buộc tổng hợp `GROUP BY production_id, date, shift` ở 2 CTE riêng trước rồi mới `FULL OUTER JOIN`, và bỏ `workcenter_id` khỏi khóa nhóm để khớp trường hợp QC kiểm cuối chuyền (`OQ-05`).

### 5. "Số liệu trong dự án là thật hay giả định?"
- **Trả lời thẳng thắn:** Doanh nghiệp, nhân sự và KPI mục tiêu (ví dụ giảm lệch tồn kho từ ~8% xuống `< 2%`) là **giả định** cho dự án học tập. Tuy nhiên toàn bộ cấu hình Odoo 18, dữ liệu gốc (16 SP, 4 BOM 2 cấp, `84,8 triệu đ` tồn đầu), mã nguồn module `mes_production_log`, 20 Test Case UAT, 2 Defect (`DEF-01`, `DEF-02`) và bài test Restore DB `minhphat_restore` đều được **triển khai và chạy thật 100%**.

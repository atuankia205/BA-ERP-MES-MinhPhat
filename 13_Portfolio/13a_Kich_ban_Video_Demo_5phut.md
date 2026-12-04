# KỊCH BẢN QUAY VIDEO DEMO 5 PHÚT & CÂU HỎI PHỎNG VẤN
### Dự án MP-ERP-01 – Số hóa quy trình Sản xuất (ERP/MES) trên Odoo 18

| Thông tin | Nội dung |
|---|---|
| Thời lượng mục tiêu | 4 phút 45 giây – 5 phút 15 giây |
| Công cụ quay gợi ý | OBS Studio / Loom / PowerPoint Screen Recording (1080p, 30fps, micro rõ) |
| Chuẩn bị trước khi bấm quay | Mở sẵn 4 tab Chrome: (1) Sơ đồ BPMN As-Is/To-Be & Fit-Gap Excel, (2) Odoo `minhphat_prod` đăng nhập `admin@minhphat.vn` (Sales/MRP/Inventory), (3) Odoo tab ẩn danh đăng nhập `totruong1@minhphat.vn` (Mobile view F12), (4) Odoo tab đăng nhập `quandoc@minhphat.vn` (Báo cáo MES & Đối chiếu) |

---

## 1. Kịch bản chi tiết theo mốc thời gian (5 phút)

| Mốc giờ | Phần | Màn hình hiển thị | Lời dẫn gợi ý (nói tự nhiên, không đọc thuộc lòng) |
|---|---|---|---|
| **0:00 – 0:40** | **1. Bài toán & Vai trò BA** | Slide 1–2 (`12c_Slide_Dao_tao_Nguoi_dung.pptx`) & `BPMN_AsIs.drawio.png` | *"Xin chào, mình là Nguyễn Anh Tuấn. Đây là dự án cá nhân mình tự đóng vai BA triển khai ERP/MES trên Odoo 18 Community cho một xưởng nội thất gỗ giả định – Minh Phát (45 nhân sự, làm theo đơn B2B). Ở quy trình As-Is, xưởng dùng Excel, phiếu giấy và nhắn Zalo cuối ca nên tồn kho lệch ~8%, hay dừng chuyền vì thiếu khung sắt và không biết công đoạn nào gây lỗi."* |
| **0:40 – 1:25** | **2. Fit-Gap, URD & Điểm thú vị của Community** | `04_Fit_Gap.xlsx` (sheet Tổng hợp) → `BPMN_ToBe.drawio.png` → `05_URD.md` | *"Sau khi khảo sát giả định 5 vai trò và kiểm chứng trực tiếp trên Odoo 18, mình lập bảng Fit-Gap 23 yêu cầu và viết URD 30 yêu cầu kèm tiêu chí chấp nhận. Điểm hay nhất là bản Community miễn phí không có app Quality và Shop Floor (Enterprise), nên mình tách rõ: 16 yêu cầu dùng chuẩn/cấu hình Odoo, còn phần Nhật ký sản lượng theo ca, Phiếu kiểm lỗi QC và Báo cáo đối chiếu là Gap — mình viết FRD kỹ thuật và tự lập trình module `mes_production_log`."* |
| **1:25 – 2:30** | **3. Demo Luồng ERP chuẩn (MTO 2 cấp + Min/Max)** | Tab Odoo `minhphat_prod`: BoM Overview `BLV-120` → `S00001` → `P00002` (RFQ) → `WH/OUT/00001` & `INV/2026/00001` | *"Trên DB sạch `minhphat_prod` (16 sản phẩm, 4 BOM, 12 quy tắc Min/Max, tồn đầu 84,8 triệu), khi Kinh doanh xác nhận đơn 10 bàn `BLV-120` (`S00001`), Odoo tự sinh BOM 2 cấp gồm MO cha và MO con mặt bàn `BTP-MB120`. Do tồn khung sắt chỉ còn 5 < Min 20, Replenishment tự sinh RFQ `P00002` đúng giá 650.000 đ từ NCC Hòa Phát. Sau khi nhập kho và hoàn tất MO 2 cấp, tồn kho tự trừ theo BOM, xuất phiếu giao và hóa đơn minh họa."* |
| **2:30 – 3:45** | **4. Demo Module MES tự phát triển (`mes_production_log`)** | Tab `totruong1` (màn hình Mobile) → Tab `quandoc` (Phiếu QC + Scrap + Báo cáo đối chiếu) | *"Đây là phần MES mình tự viết từ FRD v1.1. Đầu tiên, màn hình Nhật ký ca cho Tổ trưởng trên điện thoại: tự điền Ngày, Ca theo giờ VN, loại trừ `WC-QC` khỏi danh sách công đoạn, hiện tiến độ `Đã ghi X / Y`. Nếu vượt 100% SL MO thì bật cảnh báo vàng bắt nhập lý do làm bù; vượt 150% thì chặn cứng theo tham số động. Tiếp theo là Phiếu kiểm lỗi QC tách riêng để không cộng trùng phế phẩm: tự tính SL đạt, bắt buộc lý do lỗi, bấm 1 nút sinh ngay phiếu hủy kho `stock.scrap` đồng bộ tồn. Cuối cùng là SQL View Đối chiếu lỗi Tổ trưởng – QC dùng 2 CTE chống nhân bản dòng, tự tô đỏ cảnh báo khi chênh lệch vượt 5%."* |
| **3:45 – 4:30** | **5. UAT, Bug thực tế & Truy vết** | `10b_UAT_TestCases_and_DefectLog.xlsx` (sheet Defect_Log & Tong_hop_UAT) → `05_uat_tc13_tc15_chatter_fixed.png` → `11_Ma_tran_Truy_vet_RTM.xlsx` | *"Ở giai đoạn kiểm thử, mình thiết kế 20 Test Case phủ 100% 30 URD và chạy thực tế đạt 20/20 Pass, kể cả kiểm thử khôi phục DB `minhphat_restore`. Trong quá trình test, mình bắt được 2 lỗi thực tế: `DEF-01` (lỗi `required` trên form `confirmed` khi mở lại phiếu cũ) và `DEF-02` (Chatter hiện thẻ HTML thô do thiếu `Markup`). Cả hai đều được ghi nhận nguyên nhân gốc, vá code và Retest đóng sạch."* |
| **4:30 – 5:00** | **6. Bàn giao & Kết** | `12a`, `12b` (User Manual) & Slide đào tạo | *"Cuối cùng là tài liệu hướng dẫn sử dụng theo vai trò Thủ kho và Tổ trưởng/QC kèm slide đào tạo 10 trang. Toàn bộ 13 đầu ra từ Brief, BPMN, Fit-Gap, URD, FRD, mã nguồn module đến UAT và RTM đều nằm công khai trên portfolio. Cảm ơn anh/chị đã theo dõi!"* |

---

## 2. Bộ 5 câu hỏi phỏng vấn BA ERP/MES hay gặp & Cách trả lời từ dự án này

1. **"Vì sao em tách model `Phiếu kiểm lỗi QC` khỏi `Nhật ký sản xuất` của Tổ trưởng?"**
   - *Trả lời:* Để đảm bảo **Single Source of Truth (BR10)** và tách bạch trách nhiệm nội bộ. Nếu gộp chung, lỗi sơ bộ Tổ trưởng báo và lỗi QC kiểm dễ bị cộng trùng; ngoài ra QC cần các trường đặc thù như `SL kiểm`, `Hướng xử lý (Làm lại/Hủy)` và liên kết `stock.scrap`. Tách 2 model giúp đối chiếu chéo được chênh lệch giữa hiện trường và QC qua SQL View `mes.defect.comparison`.
2. **"Khi gặp Gap giữa yêu cầu khách hàng và Odoo chuẩn, em chọn code hay dùng SOP?"**
   - *Trả lời:* Em luôn ưu tiên **Config → SOP/Workaround → Custom Code** sau cùng. Ví dụ ở `R06` (Odoo không tự giảm/hủy MO khi giảm/hủy đơn bán MTO), em kiểm chứng 3 kịch bản rồi quyết định dùng **SOP phối hợp Kinh doanh – Kế hoạch** kết hợp `Next Activity` ở Giai đoạn 1 (`OQ-06`), không code để giảm rủi ro nâng cấp. Chỉ các Gap cốt lõi không có thay thế trên Community (nhật ký ca, QC, báo cáo đối chiếu) em mới viết module riêng.
3. **"Em từng gặp lỗi thực tế nào khi cấu hình hoặc viết đặc tả cho Dev?"**
   - *Trả lời:* Kể ngay 3 tình huống thật từ dự án: (1) Route MTO bị ẩn mặc định trong Odoo 18 và dấu cách thừa cột `Routes` làm import lỗi; (2) Bẫy `AccessError` nếu đặt `state = 'draft'` trong `ir.rule` quyền Write (phải tách khóa `confirmed` vào `write()`/`unlink()`); (3) Bug `DEF-01` lúc bấm Mở lại phiếu `confirmed` dính `required` của `is_over_mo` và Bug `DEF-02` thiếu `markupsafe.Markup` trên Chatter.
4. **"Trong SQL View đối chiếu, vì sao em dùng 2 CTE thay vì JOIN trực tiếp?"**
   - *Trả lời:* Vì theo `BR05`, một ca/MO có thể có nhiều dòng nhật ký và nhiều phiếu QC. Nếu JOIN thẳng sẽ tạo tích Đề-các làm nhân đôi `SUM`. Em bắt buộc tổng hợp `GROUP BY production_id, date, shift` ở 2 CTE riêng trước rồi mới `FULL OUTER JOIN`, và bỏ `workcenter_id` khỏi khóa nhóm để khớp trường hợp QC kiểm cuối chuyền (`OQ-05`).
5. **"Số liệu trong dự án là thật hay giả định?"**
   - *Trả lời thẳng thắn:* Doanh nghiệp, nhân sự và KPI mục tiêu (ví dụ giảm lệch tồn kho từ ~8% xuống < 2%) là **giả định** cho dự án học tập. Tuy nhiên toàn bộ cấu hình Odoo 18, dữ liệu gốc (16 SP, 4 BOM 2 cấp, 84,8 triệu tồn đầu), mã nguồn module `mes_production_log`, 20 Test Case UAT, 2 Defect và bài test Restore DB đều được **triển khai và chạy thật 100%**.

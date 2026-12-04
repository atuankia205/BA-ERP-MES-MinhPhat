# TRANG PORTFOLIO CASE STUDY & NỘI DUNG CẬP NHẬT CV (NHẮM ĐÚNG JD BA INTERN ERP/MES)
### Dự án MP-ERP-01 – Nguyễn Anh Tuấn

---

## PHẦN A – NỘI DUNG TRANG PORTFOLIO (DÁN LÊN NOTION / GITHUB / WEBSITE)

# Số hóa Quy trình Sản xuất (ERP/MES) cho Xưởng Nội thất Minh Phát – Odoo 18

> **Loại dự án:** Dự án thực hành cá nhân (End-to-End BA ERP/MES) · **Thời gian:** 25/11/2026 – 05/12/2026 (10 ngày) · **Vai trò:** Business Analyst (kiêm Cấu hình Odoo & Lập trình Module MES)  
> *Lưu ý: Tên doanh nghiệp, nhân sự và các chỉ số hiện trạng/KPI mục tiêu là giả định phục vụ học tập; toàn bộ hệ thống Odoo 18, dữ liệu gốc, mã nguồn module và 20 kịch bản UAT đều được triển khai và kiểm thử thực tế.*

### 1. Bối cảnh & Bài toán nghiệp vụ
Xưởng nội thất gỗ B2B (45 nhân sự, 2 ca, sản xuất theo đơn MTO) vận hành rời rạc bằng Excel, phiếu xuất giấy, nhắn Zalo cuối ca và sổ tay QC. Qua phân tích quy trình As-Is (7 làn BPMN), dự án rút ra **8 điểm đau (`P01–P08`)** quy về **3 nguyên nhân gốc**: dữ liệu đơn hàng–BOM–kho rời rạc, ghi nhận kho không tức thời (lệch tồn kho giả định ~8%), và thiếu dữ liệu sản xuất/chất lượng có cấu trúc tại xưởng.

### 2. Phạm vi & Phương pháp tiếp cận BA
- **Phân tích nghiệp vụ:** Project Brief, Stakeholder Register & RACI (11 nhóm), Glossary 45 thuật ngữ, 5 buổi phỏng vấn giả định (30 câu hỏi → 18 phát hiện `F01–F18`), sơ đồ **BPMN As-Is & To-Be** (Draw.io).
- **Fit-Gap trên Odoo 18 Community (`23 yêu cầu`):** kiểm chứng trực tiếp trên hệ thống demo để phân loại: **8 Fit · 8 Config · 2 Config+Gap · 5 Gap**.
  - *Quyết định BA nổi bật 1 (`R06`):* Thay vì code tùy biến rủi ro cho hành vi Odoo không tự hủy MO khi giảm/hủy SO, thiết kế **SOP phối hợp Kinh doanh – Kế hoạch** kết hợp `Next Activity`.
  - *Quyết định BA nổi bật 2 (`BR10`):* Do Odoo Community không có app Quality & Shop Floor (Enterprise), thiết kế module `mes_production_log` tách bạch **2 model** (*Nhật ký sản xuất* và *Phiếu kiểm lỗi QC*) nhằm đảm bảo nguồn tỷ lệ lỗi duy nhất (Single Source of Truth) và đối chiếu chéo qua SQL View.
- **Đặc tả & Truy vết 100%:** **URD v1.2** (30 yêu cầu MoSCoW: 18 Must, 11 Should, 1 Could; 6 câu hỏi mở `OQ-01..06` đã chốt) → **FRD Phần 1** (`FN-01..09` chuẩn Odoo) & **FRD Phần 2** (`FN-10..15` kỹ thuật module MES, phân quyền, Data Migration, Backup/Restore).

### 3. Triển khai Thực tế & Kết quả Kiểm thử (UAT)
- **Cấu hình DB sạch `minhphat_prod` (Docker Odoo 18 + PostgreSQL 16):** tiền tệ `VND`, lịch làm việc 2 ca `06:00–22:00`, bật Work Orders, Multi-Step Routes, Unarchive MTO; import sạch từ bộ Excel 8 sheet (128 công thức kiểm tra) gồm 8 đối tác, 4 Work Center, 16 sản phẩm, 4 BOM (BOM 2 cấp `BLV-120 → BTP-MB120`), 12 quy tắc Min/Max, tồn đầu kỳ khớp 100% (`1.000` đơn vị / `84.835.000 đ`).
- **Phát triển Module `mes_production_log`:** Python/XML/PostgreSQL View (8 file `.py`, 8 file `.xml`, 13 dòng ACL, 4 nhóm quyền + `ir.rule` chống bẫy `AccessError`, đồng bộ `stock.scrap`, SQL View 2 CTE chống nhân bản dòng, tham số động `ir.config_parameter`).
- **UAT & Quản lý lỗi:** Thực thi **20/20 Test Case Pass (100%)**, độ phủ Ma trận truy vết **30/30 URD (100%)**, kiểm thử thành công Backup `.zip` & Restore sang DB mới `minhphat_restore`. Ghi nhận và đóng sạch **2 lỗi thực tế**: `DEF-01` (S2 – nút Mở lại bị chặn `required` trên form `confirmed`) và `DEF-02` (S3 – thẻ HTML thô trên Chatter do thiếu `markupsafe.Markup`).
- **Bàn giao & Đào tạo:** 2 tài liệu Hướng dẫn sử dụng theo vai trò (Thủ kho/Kế hoạch và Tổ trưởng/QC) kèm bộ Slide đào tạo 10 trang.

### 4. Liên kết bộ 13 đầu ra trong kho dự án
`01_Project_Brief` · `02_Khao_sat` · `03_Quy_trinh (BPMN As-Is/To-Be)` · `04_Fit_Gap.xlsx` · `05_URD & Register` · `06_FRD (Chuẩn & Gap)` · `07_Data_Migration.xlsx` · `08_Odoo_Config (Ảnh + Backup)` · `09_Module_MES (Code Odoo 18)` · `10_UAT (20 TC + Defect Log + Sign-off)` · `11_Traceability (RTM 30/30)` · `12_Huong_dan_su_dung & Slide` · `13_Portfolio`

---

## PHẦN B – BẢN CV HOÀN CHỈNH (SẴN SÀNG COPY VÀO TOPCV / CANVA / WORD – 1 ĐẾN 2 TRANG)

> **Lưu ý bố cục:** Thiết kế gọn 2 trang, ưu tiên font dễ đọc (`Inter` / `Roboto` / `Segoe UI`), đặt **Học vấn + Bảng môn cốt lõi** và **Dự án ERP/MES Odoo 18** ở nửa trên trang 1 để vượt vòng lọc CV 10–30 giây.

### 0. Thông tin đầu CV
- **Họ và tên:** NGUYỄN ANH TUẤN
- **Vị trí ứng tuyển:** Thực tập sinh Business Analyst (Hệ thống ERP / MES)
- **Thông tin liên hệ:** SĐT · Email · Hà Nội · **Portfolio:** `[dán link rút gọn bấm được, ví dụ github.com/... hoặc bit.ly/...]`
- **Lịch sẵn sàng thực tập:** Sẵn sàng thực tập **4–5 buổi/tuần hoặc Full-time** từ tháng 12/2026 *(tốt nghiệp dự kiến 06/2027)*.

### 1. Mục tiêu nghề nghiệp (Career Objective)
> Sinh viên năm 4 Trường CNTT & Truyền thông – ĐH Công nghiệp Hà Nội (GPA 10 môn chuyên ngành BA – ERP – Kiểm thử – CSDL đạt **3.55/4.0**), có kinh nghiệm thực hành triển khai **Odoo 18 ERP/MES** (Sales, Purchase, Inventory, Manufacturing), mô hình hóa quy trình BPMN, viết tài liệu **URD/FRD**, kiểm thử **UAT** và biên soạn hướng dẫn người dùng. Mong muốn gia nhập đội ngũ triển khai với vai trò **Thực tập sinh BA ERP/MES** để trực tiếp tham gia khảo sát nghiệp vụ, đặc tả hệ thống, phối hợp Dev/Test và hỗ trợ đào tạo người dùng cuối tại doanh nghiệp sản xuất.

### 2. Học vấn & Quá trình học tập (Education)
**Đại học Công nghiệp Hà Nội (HaUI)** | *2023 – 06/2027 (dự kiến)*  
Ngành: `[Điền đúng tên ngành trên thẻ SV, ví dụ: Kỹ thuật phần mềm / Hệ thống thông tin]`  
- **GPA tích lũy:** `2.97 / 4.0` *(130 tín chỉ)* · **GPA nhóm 10 môn chuyên ngành BA – ERP – Kiểm thử – CSDL (30 TC):** **`3.55 / 4.0`**
- **Các học phần chuyên ngành nổi bật (đối chiếu bảng điểm chính thức):**
  - **Hệ quản trị doanh nghiệp điện tử – ERP (`IT6061`):** **A (9.5/10, thi 10)** — Odoo 18, quy trình kho–mua–bán, tùy biến module, Docker.
  - **Hệ quản trị cơ sở dữ liệu (`IT6012`):** **A (8.9/10, thi 10)** · **Cơ sở dữ liệu (`IT6006`):** **B (7.2/10)** — SQL, thiết kế quan hệ dữ liệu.
  - **Phân tích nghiệp vụ (`IT6134`):** **A (8.6/10)** — BABOK v3, khảo sát StRS, đặc tả SRS, BPMN, Wireframe.
  - **Phân tích & đặc tả yêu cầu phần mềm (`IT6097`):** **B+ (8.4/10, thi 9)** · **Thiết kế phần mềm (`IT6096`):** **B+ (8.0/10)**.
  - **Kiểm thử phần mềm (`IT6084`):** **B+ (8.3/10)** · **Tương tác người máy (`IT6123`):** **B+ (8.3/10)** · **Tích hợp hệ thống phần mềm (`IT6034`):** **B (7.4/10)**.
  - **Nền tảng kỹ thuật phối hợp Dev:** Lập trình .NET (**A – 8.9**), ASP.NET (**A – 8.6**), Phát triển ứng dụng di động (**A – 8.9**), Thiết kế Web (**A – 8.9**).
  - **Học phần kỳ cuối đang theo học:** Quản lý dự án CNTT (`IT6033`), Đồ án chuyên ngành (`IT6133`).

### 3. Kinh nghiệm thực tế & Dự án triển khai (Experience & Projects)

#### 1) Số hóa Quy trình Sản xuất & Kho (ERP/MES) – Odoo 18 | *11/2026 – 12/2026*
*Dự án thực hành cá nhân (Bối cảnh giả định: Xưởng nội thất gỗ B2B sản xuất theo đơn MTO) · Vai trò: Business Analyst · Link: `[link rút gọn]`*
- **Khảo sát, Quy trình & Fit-Gap:** Xây dựng Project Brief, Stakeholder Register/RACI (11 nhóm), mô hình hóa **BPMN As-Is / To-Be** (Draw.io) cho luồng *Đơn bán → Lệnh sản xuất (MO) → Xuất kho NVL → Sản xuất → Kiểm lỗi QC → Giao hàng*; lập bảng **Fit-Gap 23 yêu cầu** trên Odoo 18 Community (8 Fit, 8 Config, 2 Config+Gap, 5 Gap).
- **Đặc tả URD & FRD:** Viết **URD** (30 yêu cầu MoSCoW, tiêu chí chấp nhận Cho/Khi/Thì, chốt 6 câu hỏi mở) và **FRD** gồm **9 chức năng chuẩn Odoo** (BOM 2 cấp, MTO, Work Orders, Min/Max RFQ, SOP xử lý giảm/hủy đơn `R06`) cùng **đặc tả kỹ thuật module bổ sung `mes_production_log`** (2 model *Nhật ký sản xuất* & *Phiếu kiểm lỗi QC*, đồng bộ `stock.scrap`, SQL View đối chiếu 2 CTE chống nhân bản dòng, phân quyền 4 nhóm + `ir.rule`).
- **Cấu hình ERP, Chuyển dữ liệu & Phát triển thử nghiệm:** Triển khai DB sạch `minhphat_prod` trên Docker (Odoo 18 + PostgreSQL 16), chuẩn hóa file Excel **Data Migration 8 sheet** (16 sản phẩm, 4 BOM 2 cấp, 12 Min/Max, đối chiếu tồn đầu kỳ khớp 100%), chạy thông luồng End-to-End và lập trình hoàn chỉnh module `mes_production_log` bám sát FRD.
- **UAT, Quản lý lỗi & Đào tạo người dùng:** Lập Kế hoạch **UAT**, chạy **20/20 Test Case Pass (100%)** phủ **100% Ma trận truy vết (RTM 30/30 URD)**, ghi nhận & xử lý 2 lỗi thực tế (`DEF-01` S2, `DEF-02` S3), kiểm thử Backup/Restore DB `minhphat_restore`; biên soạn **Hướng dẫn sử dụng** cho Thủ kho & Tổ trưởng/QC và **Slide đào tạo 10 trang**.

#### 2) Triển khai & Tùy biến Hệ thống ERP Odoo 18 | *Kỳ hè 2026 (Học phần IT6061 – Điểm A: 9.5/10)*
*Vai trò: Sinh viên thực hành & Thành viên nhóm thuyết trình*
- Cấu hình dữ liệu gốc và vận hành liên thông quy trình **Order-to-Cash** và **Procure-to-Pay** qua 4 phân hệ **Sales, Purchase, Inventory, Invoicing** (gồm tình huống thiếu tồn kho phải mua bổ sung); dựng website bán hàng kết nối đơn bán và import danh mục sản phẩm từ Excel.
- Tự xây dựng các module tùy biến trên Odoo 18 (model, quan hệ `Many2one`/`One2many`, compute field, ràng buộc dữ liệu, phân quyền, List/Form/Search view) và vận hành môi trường bằng Docker Compose / PostgreSQL.
- **Kỹ năng giao tiếp & tư vấn:** Tham gia nhóm phân tích cơ cấu bộ phận, nhu cầu thông tin quản trị và so sánh các giải pháp phần mềm (Excel, KiotViet, MISA, ERP) cho chuỗi bán lẻ **CellphoneS**; trực tiếp **thuyết trình** đề xuất giải pháp triển khai Odoo bằng Docker.

#### 3) Đồ án Quản lý dự án & Phân tích nghiệp vụ Phần mềm | *2025 – 2026*
- **Hệ thống Badminton Zone** *(Học phần Quản lý dự án CNTT – Kỳ 1 Năm 4 · Vai trò: BA / Hỗ trợ PM)*: trực tiếp phụ trách lập bộ tài liệu quản trị chuẩn gồm **Bảng phân công vai trò (RACI)**, **Sổ đăng ký rủi ro (Risk Register)**, **Kế hoạch truyền thông**, **Định nghĩa DoR/DoD**, WBS và Product Backlog/Sprint Planning (Excel 13 sheet).
- **Hệ thống Đặt vé Xem phim trực tuyến** *(Học phần Phân tích nghiệp vụ – Nhóm 5 thành viên, Điểm A: 8.6/10)*: áp dụng khung **BABOK v3**, tham gia viết báo cáo khảo sát **StRS**, đặc tả **SRS (36 trang)**, vẽ **BPMN**, **Wireframe**, **User Flow**, viết **FRD** cho phân hệ Thanh toán & Quản lý phim và xây dựng bảng truy vết / kịch bản **UAT** *(ghi chú rõ KPI mục tiêu là số liệu giả định)*.

#### 4) Kinh nghiệm Kiểm thử Phần mềm & Đồ án chuyên ngành | *2025 – 2026*
- **Kiểm thử Website thương mại điện tử** *(Học phần Kiểm thử phần mềm – Điểm B+: 8.3/10)*: tự lập bộ **Test Plan Excel 5 sheet** (`TraceabilityMatrix`, `TestCases`, `TestLog`, `DefectReport`, `TestReport`), thiết kế kịch bản theo kỹ thuật phân vùng tương đương, kiểm thử hộp đen và hộp trắng.
- **Đồ án chuyên ngành – Hệ thống bán lẻ Laptop88** *(Kỳ 1 Năm 4)*: phân tích bối cảnh doanh nghiệp, viết yêu cầu miền (`Domain Requirements`), đánh giá yêu cầu phi chức năng (NFR) và đặc tả chi tiết Use Case Thanh toán trực tuyến.

### 4. Kỹ năng & Công cụ (Skills & Tools)
- **Phân tích nghiệp vụ & QLDA:** URD, FRD, SRS, Fit-Gap Analysis, BPMN (As-Is/To-Be), MoSCoW, BABOK v3, RACI, WBS, Risk Register, UAT Plan & Test Cases, Defect Tracking, Traceability Matrix (RTM), User Manual & Training.
- **Hệ thống ERP / MES:** **Odoo 18 Community** (Manufacturing/MRP, Inventory, Purchase, Sales, Invoicing, Website), BOM nhiều cấp, Routing/Work Centers, MTO, Reordering Rules (Min/Max), Scrap, phát triển module tùy biến cơ bản.
- **Dữ liệu, Công cụ & Phối hợp Dev/Test:** **Excel** (VLOOKUP, Pivot, Data Validation, Data Migration), **SQL / PostgreSQL** (truy vấn, CTE, View, `psql`, Backup/Restore), Draw.io (BPMN/ERD/Wireframe), REST API / JSON / XML cơ bản, Python / C# .NET cơ bản, Docker Compose, MS Word / PowerPoint.
- **Ngoại ngữ:** Tiếng Anh đọc hiểu tài liệu kỹ thuật & giao diện ERP tiếng Anh *(điền thêm chứng chỉ Aptis/TOEIC nếu có)*.

---

## PHẦN C – CHECKLIST 7 ĐIỂM RÀ SOÁT TRƯỚC KHI XUẤT PDF CV
1. **Kiểm tra tên ngành chính xác** trên thẻ sinh viên / cổng đào tạo HaUI trước khi điền vào mục Học vấn.
2. **Dán thẳng link rút gọn bấm được** (`github.com/...` hoặc `bit.ly/...`) thay vì chữ `[Xem chi tiết]` để tránh chết link khi xuất PDF TopCV.
3. **Ghi rõ lịch sẵn sàng thực tập** (số buổi/tuần hoặc Full-time) ngay đầu CV.
4. **Giữ đúng thứ tự ưu tiên dự án:** (1) ERP/MES Minh Phát → (2) Học phần ERP Odoo 18 → (3) Badminton Zone & Đặt vé xem phim → (4) Kiểm thử & Laptop88.
5. **Ghi rõ "(giả định)"** cho doanh nghiệp Minh Phát và các KPI mục tiêu; giữ trung thực **GPA tích lũy 2.97/4.0** đi kèm **GPA chuyên ngành BA–ERP–QA–CSDL 3.55/4.0**.
6. **Gọi đúng dự án Đặt vé xem phim là đồ án nhóm 5 thành viên (học phần Phân tích nghiệp vụ, 8.6/A)** để xóa hiểu nhầm "làm vội 1 tháng" và làm nổi bật kỹ năng làm việc nhóm.
7. Giữ độ dài gọn **2 trang**, xuất PDF, mở trên trình duyệt bấm thử toàn bộ link trước khi nộp đơn.

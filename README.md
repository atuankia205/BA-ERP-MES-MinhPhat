# Số hóa Quy trình Sản xuất & Kho (ERP / MES) trên Odoo 18 Community

> **Case Study Portfolio – Vị trí Business Analyst (ERP / MES)**  
> **Doanh nghiệp mô phỏng:** Công ty Cổ phần Nội thất Minh Phát (sản xuất nội thất gỗ B2B theo đơn – Make-to-Order, 45 nhân sự, 2 ca)  
> **Vai trò:** Business Analyst · ERP & MES Implementer (Nguyễn Anh Tuấn)  
> **Nền tảng:** Odoo 18.0 Community · PostgreSQL 16 · Docker Compose · Custom Module `mes_production_log`  
> **Thời gian thực hiện:** 25/11/2026 – 05/12/2026 (10 ngày)  
> **Video Demo 5 phút:** `[Đang cập nhật link YouTube / Loom – Xem kịch bản tại 13_Portfolio/13a_Kich_ban_Video_Demo_5phut.md]`

> [!NOTE]
> Tên doanh nghiệp, nhân sự và các chỉ số hiện trạng/KPI mục tiêu là **giả định** phục vụ học tập. Toàn bộ hệ thống Odoo 18, dữ liệu gốc 2 cấp, mã nguồn module `mes_production_log`, **20 Test Case UAT** và **2 lỗi thực tế (`DEF-01`, `DEF-02`)** đều được cấu hình, lập trình và kiểm thử trực tiếp trên Docker.

---

## 1. Tóm tắt nhanh (Executive Summary)

| Hạng mục | Kết quả đạt được |
|---|---|
| **Phân tích nghiệp vụ** | 11 nhóm Stakeholder & ma trận RACI · 45 thuật ngữ · 5 buổi khảo sát giả định (30 câu hỏi → 18 phát hiện `F01–F18`) · Sơ đồ **BPMN As-Is & To-Be** |
| **Fit-Gap & Đặc tả** | **23 hạng mục Fit-Gap** (8 Fit · 8 Config · 2 Config+Gap · 5 Gap) · **URD v1.2** (30 yêu cầu MoSCoW, 6 câu hỏi mở đã chốt) · **FRD Phần 1 & 2** (`FN-01` → `FN-15`) |
| **Triển khai ERP & Dữ liệu** | DB sạch `minhphat_prod` (VND, lịch 2 ca `06:00–22:00`), bộ Excel **Data Migration 8 sheet** (128 công thức kiểm tra): 8 đối tác, 4 Work Center, 16 SP, 4 BOM 2 cấp, 12 Min/Max, đối chiếu tồn đầu kỳ khớp **100%** (`1.000` ĐV / `84.835.000 đ`) |
| **Custom Module MES** | Tự phát triển [`mes_production_log`](09_Module_MES/mes_production_log) (Python/XML/PostgreSQL View): 2 model độc lập, đồng bộ `stock.scrap`, SQL View 2-CTE, 4 nhóm phân quyền + `ir.rule` |
| **Kiểm thử & Bàn giao** | **UAT 20/20 Pass (100%)** · **RTM 30/30 URD (100%)** · Đóng sạch **2/2 lỗi thực tế** (`DEF-01`, `DEF-02`) · Kiểm chứng Backup/Restore DB `minhphat_restore` · 2 Sổ tay người dùng & Slide đào tạo 10 trang |

---

## 2. Bài toán nghiệp vụ (Pain Points) & Mục tiêu giải pháp

### Hiện trạng (As-Is) & 3 nguyên nhân gốc
Xưởng sản xuất 3 dòng sản phẩm chính (**Bàn `BLV-120`**, **Ghế `GVP-01`**, **Tủ `THS-02`**) theo mô hình MTO nhưng vận hành rời rạc bằng Excel, phiếu xuất viết tay, báo cáo Zalo cuối ca và sổ tay QC. Phân tích quy trình As-Is (7 làn BPMN) rút ra **8 điểm đau (`P01–P08`)** quy về **3 nguyên nhân gốc**:
1. **Dữ liệu rời rạc:** Đơn bán, định mức NVL (BOM) và tồn kho nằm ở nhiều file Excel tách biệt → lập lệnh mất ~2 giờ/ngày, xuất vượt định mức không ai kiểm soát (`P03, P04`).
2. **Ghi nhận kho không tức thời:** Phiếu xuất giấy nhập lại cuối ngày → tồn kho lệch giả định ~8%, thiếu khung sắt giữa ca gây dừng chuyền và phải mua gấp giá cao (`P01, P02`).
3. **Thiếu dữ liệu xưởng có cấu trúc:** Tổ trưởng nhắn Zalo, QC ghi sổ tay → báo cáo sản lượng chậm tới 10:00 hôm sau, không biết công đoạn nào gây lỗi hay thời gian dừng máy (`P05–P08`).

### Mục tiêu & KPI kỳ vọng *(giả định, đo sau 3 tháng vận hành)*
- Liên thông toàn bộ luồng **Đơn bán → Lệnh sản xuất 2 cấp → Mua/Nhập NVL → Sản xuất → Kiểm lỗi QC → Giao hàng** trên một cơ sở dữ liệu duy nhất.
- Giảm chênh lệch tồn kho NVL từ ~8% xuống **< 2%**; giảm dừng chuyền vì thiếu NVL từ ~6 lần/tháng xuống **≤ 1 lần/tháng**; giảm thời gian lập MO xuống **< 30 phút/ngày**; có báo cáo sản lượng & lỗi **ngay khi kết thúc ca**.

---

## 3. Kiến trúc giải pháp & Các quyết định BA trọng tâm

### 3.1 Quy trình mục tiêu (To-Be BPMN 9 làn)
Sơ đồ phân biệt rõ bước **Odoo chuẩn tự động** (xanh dương), vùng **Gap xử lý bằng module `mes_production_log`** (cam), và toàn bộ điểm đau `P01–P08` đã được giải quyết:

![Quy trình To-Be BPMN 9 làn trên Odoo 18](03_Quy_trinh/BPMN_ToBe.drawio.png)

### 3.2 Cấu hình ERP chuẩn (Sales – Purchase – Inventory – Manufacturing)
- **BOM 2 cấp & MTO (`FN-01`, `FN-02`):** Unarchive route `Replenish on Order (MTO)` (bị ẩn mặc định từ Odoo 17+), cấu hình `BLV-120` gồm bán thành phẩm `BTP-MB120` (*Mặt bàn cắt dán cạnh*). Xác nhận đơn bán `S00001` (`10 BLV-120`) tự động sinh đồng thời MO cha và MO con 2 cấp.
- **Chủ động NVL & Kiểm soát định mức (`FN-04`, `FN-07`):** Thiết lập 12 quy tắc **Min/Max** gắn `Vendor Price` và `Lead time` tự sinh RFQ đúng đơn giá NCC (`P00001`, `P00002`); bật `Flexible Consumption = Allowed with warning` (và kiểm thử chặn cứng `Blocked` ở UAT).
- **Quyết định BA nổi bật – Dùng SOP thay vì Custom Code (`R06` / `OQ-06`):** Kiểm chứng thực tế cho thấy Odoo tự sinh MO bổ sung khi tăng SL đơn bán, nhưng **không tự giảm/hủy MO** khi giảm hoặc hủy đơn. Thay vì viết code tùy biến rủi ro, dự án chuẩn hóa **SOP 4 bước phối hợp Kinh doanh – Kế hoạch** kết hợp `Next Activity (Exception)`, lọc theo `Source = mã đơn bán`, ghi Chatter và bấm `Mark Done`.

![Cấu trúc BOM 2 cấp BLV-120 trên Odoo 18](08_Odoo_Config/screenshots/D7/03_bom_2cap_blv120.png)

### 3.3 Thiết kế & Phát triển Module Custom `mes_production_log` (Giải quyết Gap Odoo Community)
Do bản **Odoo 18 Community** không bao gồm các app *Quality* và *Shop Floor* (chỉ có trên Enterprise), mình thiết kế FRD kỹ thuật (`06b_FRD_Gap_MES.md` v1.1) và lập trình hoàn chỉnh module [`mes_production_log`](09_Module_MES/mes_production_log):

1. **Tách 2 Model độc lập đảm bảo *Single Source of Truth* (`BR10`):**
   - **`mes.production.log` (Nhật ký sản xuất theo ca – `FN-10`):** Tối ưu màn hình điện thoại (`< 1 phút/lần`), tự quy đổi giờ server UTC sang múi giờ Việt Nam (`Asia/Ho_Chi_Minh`) để mặc định Ca 1/Ca 2, chặn chọn nhầm `WC-QC`, hiển thị tiến độ lũy kế `"Đã ghi X / Y"` (cộng cả `draft + confirmed`, loại trừ `self._origin.id` chống lỗi `NewId`). Vượt 100% SL MO bật cảnh báo mềm bắt buộc nhập lý do làm bù; vượt **150%** (đọc từ `ir.config_parameter`) chặn cứng; ghi nhận dừng máy theo **5 lý do chuẩn** (`OQ-04`).
   - **`mes.qc.inspection` (Phiếu kiểm lỗi QC – `FN-11`):** Nguồn duy nhất tính tỷ lệ lỗi chính thức; mặc định công đoạn `QC cuối chuyền` (`OQ-05`), `@api.onchange` tự tính `SL đạt`, bắt buộc lý do lỗi & hướng xử lý (`Làm lại` / `Hủy`). Tích hợp nút **1 bấm tạo phiếu hủy kho `stock.scrap`** điền sẵn toàn bộ trường kiểm chứng thực tế trên Odoo 18, đồng bộ trạng thái `scrap_state` để khóa mở lại phiếu QC khi kho đã hủy `Done`.
2. **Báo cáo chuẩn xác & SQL View 2-CTE (`FN-12`):**
   - Báo cáo tỷ lệ lỗi chính thức trên Pivot chỉ tổng hợp `SUM(SL kiểm)` và `SUM(SL lỗi)` (loại bỏ `AVG` làm sai tỷ lệ có trọng số).
   - Model **`mes.defect.comparison`** (`_auto = False`) viết bằng **PostgreSQL View gồm 2 CTE `GROUP BY production_id, date, shift` độc lập + `FULL OUTER JOIN` + `ROW_NUMBER()`** để chống nhân bản dòng (Cartesian product) khi 1 ca có nhiều phiếu (`BR05`), tránh chia cho 0 khi `SL kiểm QC = 0`, đọc ngưỡng động `5%` từ `ir_config_parameter` (`OQ-02`) và tự tô đỏ cảnh báo rà soát.
3. **Phân quyền 4 nhóm & Tránh bẫy `AccessError` (`FN-13`):**
   - 4 nhóm (`MES: Xem báo cáo`, `Tổ trưởng`, `Nhân viên QC`, `Quản đốc`). Record Rule (`ir.rule`) chỉ kiểm soát **quyền sở hữu**, còn khóa sửa/xóa bản ghi đã `confirmed` xử lý trong `write()`/`unlink()` để không chặn thao tác chuyển `draft → confirmed`. Chỉ Quản đốc được mở lại phiếu qua Wizard kèm tự động lưu vết vào **Chatter** (`OQ-03`).

| Nhật ký ca tối ưu trên Mobile (`FN-10`) | Phiếu kiểm lỗi QC & đồng bộ `stock.scrap` (`FN-11`) |
|---|---|
| ![Form Nhật ký sản xuất trên màn hình di động](10_UAT/screenshots/04_uat_tc10_mobile_form.png) | ![Phiếu kiểm lỗi QC liên kết phiếu hủy Scrap](09_Module_MES/screenshots/04_smoke_qc_scrap.png) |

![Báo cáo SQL View 2-CTE đối chiếu lỗi Tổ trưởng và QC tô đỏ cảnh báo lệch trên 5%](09_Module_MES/screenshots/05_smoke_reports_comparison.png)

---

## 4. Kết quả Kiểm thử Nghiệm thu (UAT) & Quản lý lỗi thực tế

- **Tỷ lệ đạt:** **20/20 Test Case Pass (100%)** — gồm 11/11 TC nhóm **Must (100%)** và 9/9 TC nhóm **Should (100%)**.
- **Độ phủ Ma trận truy vết (RTM):** **30/30 URD (100%)** ánh xạ kín 2 chiều `Khảo sát (F) → Quy tắc (BR/OQ) → Fit-Gap (R) → FRD (FN-01..15) → Test Case (TC-01..20)`.
- **Kiểm thử an toàn dữ liệu (`TC-20` / `URD-29`):** Backup thành công `minhphat_prod` (`.zip`) và **Restore sạch sang DB mới `minhphat_restore`**, xác nhận nguyên vẹn 16 SP, 4 BOM, MO và dữ liệu MES.
- **2 lỗi thực tế phát hiện trong Smoke Test / UAT & đã vá đóng sạch (0 lỗi mở):**
  1. **`DEF-01` (S2 – Cao · Closed):** Khi phiếu mới đẩy lũy kế vượt SL MO, mở phiếu cũ `confirmed` (`LOG/2026/0003`) bấm **Mở lại** bị Odoo chặn `Invalid fields: Lý do vượt SL MO` trên form `readonly` → Đã vá điều kiện `required` chỉ áp dụng ở `draft`, tách `_compute_is_over_mo` và thêm context `mes_skip_constraints` trong Wizard.
  2. **`DEF-02` (S3 – Trung bình · Closed):** Chatter hiển thị thô thẻ HTML `<b>`, `<br/>` do Odoo 18 auto-escape chuỗi trong `message_post` → Đã vá bằng `markupsafe.Markup` và Retest Pass trên cả `LOG/2026/0003` (`TC-13`) và `QC/2026/0002` (`TC-15`).

![Bằng chứng Retest DEF-01 và DEF-02 trên Chatter LOG/2026/0003](10_UAT/screenshots/05_uat_tc13_tc15_chatter_fixed.png)

---

## 5. Cấu trúc kho tài liệu (Repository Structure)

| STT | Thư mục / Tài liệu | Mô tả nội dung bàn giao |
|---|---|---|
| 01 | [01_Project_Brief/](01_Project_Brief/) | [Project Brief](01_Project_Brief/01_Project_Brief.md), [Stakeholder Register & RACI](01_Project_Brief/01b_Stakeholder_RACI.md), [Glossary 45 thuật ngữ](01_Project_Brief/01c_Glossary.md) |
| 02 | [02_Khao_sat/](02_Khao_sat/) | [Biên bản khảo sát 5 buổi (30 câu hỏi → 18 phát hiện F01–F18)](02_Khao_sat/02_Bien_ban_khao_sat.md) |
| 03 | [03_Quy_trinh/](03_Quy_trinh/) | Sơ đồ BPMN [As-Is](03_Quy_trinh/03a_AsIs.md) ([.drawio](03_Quy_trinh/BPMN_AsIs.drawio) / [PNG](03_Quy_trinh/BPMN_AsIs.drawio.png)) & [To-Be](03_Quy_trinh/03b_ToBe.md) ([.drawio](03_Quy_trinh/BPMN_ToBe.drawio) / [PNG](03_Quy_trinh/BPMN_ToBe.drawio.png)) |
| 04 | [04_Fit_Gap/](04_Fit_Gap/) | [Bảng phân tích Fit-Gap 23 yêu cầu (4 sheet, công thức động & Checklist D7)](04_Fit_Gap/04_Fit_Gap.xlsx) |
| 05 | [05_URD/](05_URD/) | [URD v1.2 (30 yêu cầu MoSCoW, AC Cho/Khi/Thì, 6 OQ đã chốt)](05_URD/05_URD.md) & [URD Register](05_URD/05_URD_Register.xlsx) |
| 06 | [06_FRD/](06_FRD/) | [FRD Phần 1 – 9 chức năng chuẩn Odoo (`FN-01..09`)](06_FRD/06a_FRD_Chuan.md) & [FRD Phần 2 – Module MES, Phân quyền, Data Migration & Backup (`FN-10..15`)](06_FRD/06b_FRD_Gap_MES.md) |
| 07 | [07_Data_Migration/](07_Data_Migration/) | [Bộ Excel chuyển đổi dữ liệu 8 sheet (128 công thức đối chiếu)](07_Data_Migration/07_Data_Migration_MinhPhat.xlsx) & [Kế hoạch chuyển đổi dữ liệu](07_Data_Migration/07_Ke_hoach_Chuyen_du_lieu.md) |
| 08 | [08_Odoo_Config/](08_Odoo_Config/) | [Báo cáo cấu hình & nghiệm thu D7](08_Odoo_Config/08_Bao_cao_Cau_hinh_va_Nghiem_thu_D7.md) cùng bộ ảnh chụp [D1](08_Odoo_Config/screenshots/D1/) & [D7](08_Odoo_Config/screenshots/D7/) *(file `.zip` backup được loại khỏi Git qua `.gitignore`)* |
| 09 | [09_Module_MES/](09_Module_MES/) | [Thiết kế kỹ thuật MES](09_Module_MES/09_Thiet_ke_Ky_thuat_MES.md), toàn bộ mã nguồn Odoo 18 **[`mes_production_log/`](09_Module_MES/mes_production_log/)** và [ảnh Smoke Test](09_Module_MES/screenshots/) |
| 10 | [10_UAT/](10_UAT/) | [Kế hoạch UAT](10_UAT/10a_Ke_hoach_UAT.md), [20 Test Case & Defect Log](10_UAT/10b_UAT_TestCases_and_DefectLog.xlsx), [Biên bản nghiệm thu Sign-off](10_UAT/10c_Bien_ban_Nghiem_thu_UAT.md) & [ảnh UAT](10_UAT/screenshots/) |
| 11 | [11_Traceability/](11_Traceability/) | [Ma trận truy vết 2 chiều RTM (30/30 URD – 100% Pass)](11_Traceability/11_Ma_tran_Truy_vet_RTM.xlsx) |
| 12 | [12_Huong_dan_su_dung/](12_Huong_dan_su_dung/) | [Sổ tay Thủ kho & Kế hoạch](12_Huong_dan_su_dung/12a_Huong_dan_Thu_kho_va_Ke_hoach.md), [Sổ tay Tổ trưởng, QC & Quản đốc](12_Huong_dan_su_dung/12b_Huong_dan_To_truong_va_QC.md) & [Slide đào tạo PowerPoint 10 trang](12_Huong_dan_su_dung/12c_Slide_Dao_tao_Nguoi_dung.pptx) |
| 13 | [13_Portfolio/](13_Portfolio/) | [Kịch bản Video Demo 5 phút & Q&A phỏng vấn](13_Portfolio/13a_Kich_ban_Video_Demo_5phut.md) · [Case Study & CV](13_Portfolio/13b_Portfolio_Case_Study_va_Cap_nhat_CV.md) |

---

## 6. Liên hệ
- **Nguyễn Anh Tuấn** – Sinh viên năm 4, Trường CNTT & Truyền thông – ĐH Công nghiệp Hà Nội (HaUI)
- **Định hướng:** Business Analyst / ERP & MES Implementation Consultant
- **Email:** `nguyenanhtuanthcstp@gmail.com` · **GitHub:** https://github.com/atuankia205

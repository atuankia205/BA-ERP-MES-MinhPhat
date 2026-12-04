# BÁO CÁO CẤU HÌNH HỆ THỐNG VÀ NGHIỆM THU D7
### Dự án MP-ERP-01 – Công ty CP Nội thất Minh Phát (giả định)

| Thông tin | Nội dung |
|---|---|
| Phiên bản | 1.0 |
| Ngày nghiệm thu | 03/12/2026 |
| Người thực hiện | Nguyễn Anh Tuấn – BA |
| Database nghiệm thu | `minhphat_prod` (Odoo 18.0-20261112 / PostgreSQL 16, không Demo Data) |
| Bản sao lưu (Backup) | `08_Odoo_Config\backup\minhphat_prod_D7_E2E.zip` (5,27 MB – chứa đủ `dump.sql`, `manifest.json` và filestore) |
| Tài liệu đối chiếu | `06a_FRD_Chuan.md` v1.1 (FN-01–FN-09), `07_Ke_hoach_Chuyen_du_lieu.md` v1.1, `07_Data_Migration_MinhPhat.xlsx` |

---

## 1. Kết quả cấu hình hệ thống (Bước 0 – Tiền điều kiện)

| Hạng mục | Cấu hình thực tế trên `minhphat_prod` | Bằng chứng | Kết quả |
|---|---|---|---|
| Công ty & Tiền tệ | Công ty CP Nội thất Minh Phát · Tiền tệ **VND** · Múi giờ **Asia/Ho_Chi_Minh** | `screenshots\D7\01_db_clean_settings.png` | Đạt |
| Phân hệ đã cài | Sales, Purchase, Inventory, Manufacturing, Invoicing | `manifest.json` trong `.zip` | Đạt |
| Cấu hình bắt buộc C1–C5 | Đã bật **Work Orders** (C1), **Multi-Step Routes** (C2), Unarchive **MTO** (C3), bật **Units of Measure** (C4), tắt **Lots & Serial Numbers** (C5) | `01_db_clean_settings.png` | Đạt |
| Danh mục nền | 3 nhóm sản phẩm (*Thành phẩm, Bán thành phẩm, Nguyên vật liệu*), 6 UoM (*Cái, Tấm, Bộ, Mét, Lít, Kg*), lịch làm việc **2 ca (06:00–22:00)** | `01_db_clean_settings.png`, `04_reconciliation_stock.png` | Đạt |

---

## 2. Kết quả chuyển đổi dữ liệu gốc & Đối chiếu (Reconciliation – URD-28)

| Bước | Đối tượng | Chuẩn kỳ vọng (`07_Kiem_tra_Tong_hop`) | Thực tế trên `minhphat_prod` | Bằng chứng | Trạng thái |
|---|---|---|---|---|---|
| Test lỗi | Thử file sai định dạng (URD-28 AC2) | Odoo phát hiện và báo lỗi theo dòng | Báo lỗi rõ dòng sai trước khi Import | `02_import_validation_error.png` | Đạt |
| 1 | Đối tác (`res.partner`) | 8 (5 NCC, 3 KH), giữ số `0` đầu | 8 (5 NCC, 3 KH), giữ nguyên số `0` đầu | — | Đạt |
| 2 | Trung tâm sản xuất (`mrp.workcenter`) | 4 (`WC-CAT`, `WC-LAP`, `WC-SON`, `WC-QC`) | 4 mã đúng chuẩn, gắn lịch 2 ca (`WC-QC` không gắn BOM) | `03_bom_2cap_blv120.png` | Đạt |
| 3 | Sản phẩm (`product.template`) | 16 (3 TP, 1 BTP, 12 NVL) | 16 (đã dọn sạch thẻ trùng rác, sửa dấu cách cột `Routes` trong Excel) | `04_reconciliation_stock.png` | Đạt |
| 4 | BOM 2 cấp (`mrp.bom`) | 4 BOM (22 NVL, 9 công đoạn) | 4 BOM (gồm BOM 2 cấp `BLV-120` → `BTP-MB120`), `Allowed with warning` | `03_bom_2cap_blv120.png` | Đạt |
| 5 | Quy tắc Min/Max (`orderpoint`) | 12 quy tắc (Trigger = Auto) | 12 quy tắc hoạt động | `06_auto_rfq_with_price.png` | Đạt |
| 6 | Tồn kho đầu kỳ (`stock.quant`) | 12 NVL · Tổng SL **1.000** · Giá trị **84.835.000 đ** | 12 NVL · Tổng SL **1.000,00** · Tổng giá trị **84.835.000 đ** | `04_reconciliation_stock.png` | **Khớp 100%** |

---

## 3. Kết quả chạy thông luồng End-to-End (`10 BLV-120`)

| Bước | Chức năng FRD | Mã chứng từ thực tế | Kết quả quan sát | Bằng chứng |
|---|---|---|---|---|
| 1 | FN-02 (MTO) | `S00001` → `WH/MO/00001` (`BLV-120`) + MO con (`BTP-MB120`) | Xác nhận đơn bán `10 BLV-120` (KH `KH-01`) tự động sinh MO cha và MO con 2 cấp | `05_so_auto_mo_2cap.png` |
| 2 | FN-03 & FN-07 | `P00001` (An Cường – **1.430.000 đ**), `P00002` (Hòa Phát – **42.900.000 đ**) | Replenishment tự sinh 2 RFQ đúng đơn giá NCC (gồm VAT 10% mặc định của cấu hình VN), tổng **44.330.000 đ** | `06_auto_rfq_with_price.png`, `06b_rfq_detail_khung.png` |
| 3 | FN-08 | Receipt từ `P00001`, `P00002` | Xác nhận PO và Validate phiếu nhập kho → tồn `On Hand` tăng ngay, MO chuyển `Ready` | `07_mo_done_stock_moves.png` |
| 4 | FN-04, FN-05, FN-06 | MO con `BTP-MB120` → MO cha `WH/MO/00001` | Hoàn tất công đoạn và Produce All theo đúng thứ tự 2 cấp → tồn thành phẩm `BLV-120` tăng `10`, trừ NVL tự động | `07_mo_done_stock_moves.png` |
| 5 | FN-06 (Delivery & Invoice) | `WH/OUT/00001` (Done), `INV/2026/00001` (Posted – **26.950.000 đ**) | Xuất giao đủ `10 BLV-120` (đã tắt thông báo SMS mặc định); hóa đơn minh họa khớp đơn giá `2.450.000 đ × 10` + VAT 10% | `08_delivery_and_invoice.png` |

---

## 4. Tiền kiểm kỹ thuật cho D8 (`stock.scrap`) và Bài học kinh nghiệm

### 4.1 Kết quả tiền kiểm API `stock.scrap` trên Odoo 18
- Đã kiểm tra trực tiếp model `stock.scrap` trên `minhphat_prod`:
  - Đủ các trường: `product_id`, `scrap_qty`, `product_uom_id`, `production_id`, `workorder_id`, `location_id`, `scrap_location_id`, `origin`, `state`.
  - Vị trí phế phẩm `Virtual Locations/Scrap` đang hoạt động bình thường.
  - Phương thức `action_validate()` thực thi trừ tồn kho bình thường.
- **Áp dụng vào thiết kế D8 (`mes.qc.inspection`):** nút *Tạo phiếu hủy (Scrap)* sẽ tạo bản ghi `stock.scrap` ở trạng thái `draft` điền sẵn đầy đủ các trường trên, gắn `scrap_id` ngược về phiếu QC và mở form để QC kiểm tra `location_id` rồi bấm **Validate** (`action_validate()`).

### 4.2 Các lỗi cấu hình gặp phải ở D7 & Cách xử lý (Bài học kinh nghiệm)
1. **Dấu cách thừa sau dấu phẩy ở cột `Routes` trong Excel import:** `"Replenish on Order (MTO), Manufacture"` khiến Odoo không khớp được tên route thứ hai khi import. Đã sửa chuẩn thành `"Replenish on Order (MTO),Manufacture"` trong `07_Data_Migration_MinhPhat.xlsx`.
2. **Thẻ sản phẩm rác phát sinh khi thử import:** đã kiểm tra và dọn sạch về đúng 16 sản phẩm chuẩn trước khi chạy đối chiếu.
3. **Thông báo SMS mặc định trên phiếu giao hàng (`WH/OUT`):** Odoo 18 mặc định bật SMS confirmation khi Validate phiếu xuất. Đã tắt trong `Inventory → Configuration → Settings` để luồng giao hàng chạy mượt.
4. **Thuế VAT 10% mặc định theo gói bản địa hóa Việt Nam:** khi chạy Replenishment/Invoice, hệ thống tự cộng VAT 10% (`24.500.000 → 26.950.000 đ`, `40.300.000 → 44.330.000 đ`) — ghi chú rõ cho kịch bản kiểm thử UAT ở D9.

---

## 5. Kết luận nghiệm thu D7
- **Đạt 12/13 mục** của `Checklist D7` trong `04_Fit_Gap.xlsx` (mục #11 *Tạo nhóm quyền và record rule cho module MES* thuộc phạm vi cài đặt ở **D8**).
- **Backup:** đã hoàn thành bản sao lưu `.zip` (`minhphat_prod_D7_E2E.zip`). Kiểm thử khôi phục sang DB `minhphat_restore` (`URD-29 AC1`) sẽ được thực thi chính thức trong kịch bản **UAT D9**.
- **Kết luận:** Đủ điều kiện đóng D7 và chuyển sang **D8 (Lập trình & Cài đặt module `mes_production_log`)**.

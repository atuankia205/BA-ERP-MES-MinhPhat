# KẾ HOẠCH CHUYỂN ĐỔI DỮ LIỆU GỐC (DATA MIGRATION)
### Dự án MP-ERP-01 – Công ty CP Nội thất Minh Phát (giả định)

| Thông tin | Nội dung |
|---|---|
| Phiên bản | 1.1 (đã đồng bộ sau rà soát Checklist 3 – D6) |
| Ngày | 01/12/2026 |
| Người soạn | Nguyễn Anh Tuấn – BA |
| Tài liệu liên quan | URD-28, Fit-Gap R22, FRD FN-01, FN-07, FN-14 |
| File dữ liệu mẫu | [07_Data_Migration_MinhPhat.xlsx](07_Data_Migration_MinhPhat.xlsx) |

## 1. Mục tiêu và nguyên tắc làm sạch dữ liệu
- Đưa toàn bộ dữ liệu gốc của 3 sản phẩm chính (`BLV-120`, `GVP-01`, `THS-02`), 1 bán thành phẩm (`BTP-MB120`), 12 NVL, 4 Work Center, 4 BOM, 12 quy tắc tồn tối thiểu và tồn đầu kỳ từ Excel vào database sạch `minhphat_prod` ở **D7**.
- **Quy tắc chuẩn hóa (Data Cleansing):**
  - Mã nội bộ (`Internal Reference`) viết HOA, không dấu, không khoảng trắng, dùng dấu `-` (ví dụ: `BLV-120`, `NVL-MDF18`); không trùng mã nội bộ giữa các sản phẩm.
  - Khi import các bảng phụ thuộc (`05_Reordering_Rules`, `06_Opening_Stock`), luôn **map sản phẩm theo `Internal Reference`** thay vì map theo tên.
  - Cột `Phone` và `Tax ID (MST)` trong `01_Partners` định dạng kiểu **Text (`@`)** để giữ đủ số `0` ở đầu (`024...`, `010...`).
  - Mọi NVL mua ngoài bắt buộc có đầy đủ: **Nhà cung cấp mặc định**, **Giá mua (`Vendor Price (VND)` map vào `seller_ids/price`)**, **Lead time (ngày)** và **Route = Buy** (BR04).
  - Mọi sản phẩm đều đặt `Product Type = Goods`, bật `Track Inventory`, và **tắt Lot/Serial** (ngoài phạm vi).

## 2. Thứ tự import và đối chiếu (Reconciliation)

| Bước | Đối tượng Odoo | Sheet trong file Excel | Số dòng chuẩn | Cách đối chiếu sau import |
|---|---|---|---|---|
| 0 | Tiền điều kiện DB sạch (`res.company`, `uom.uom`, `product.category`, `resource.calendar`) | `00_Huong_dan_Import` | — | Đổi tiền tệ công ty sang **VND**; bật C1–C5 (Work Orders, Multi-Step Routes, Unarchive MTO, UoM, tắt Lot/Serial); tạo sẵn 3 nhóm SP (*Thành phẩm, Bán thành phẩm, Nguyên vật liệu*), bộ UoM (*Cái, Tấm, Bộ, Mét, Lít, Kg*) và lịch làm việc **2 ca (06:00–22:00)** |
| 1 | Nhà cung cấp & Khách hàng (`res.partner`) | `01_Partners` | 8 (5 NCC, 3 KH) | Kiểm tra đủ 5 Vendors, 3 Customers; SĐT và MST giữ nguyên số `0` ở đầu |
| 2 | Trung tâm sản xuất (`mrp.workcenter`) | `03_Work_Centers` | 4 | Kiểm tra đủ 4 mã: `WC-CAT`, `WC-LAP`, `WC-SON`, `WC-QC` gắn lịch 2 ca (`WC-QC` dùng mặc định cho phiếu kiểm MES theo OQ-05) |
| 3 | Sản phẩm (`product.template`) | `02_Products` | 16 (3 TP, 1 BTP, 12 NVL) | Lọc theo Product Category; kiểm tra route `MTO + Manufacture` cho 4 mã SX và `Buy` + Vendor + `Vendor Price (VND)` + Lead time cho 12 NVL |
| 4 | Định mức NVL (`mrp.bom`) | `04_BOM_2Cap` | 4 BOM (22 dòng NVL, 9 công đoạn – tổng 31 dòng) | Khuyến nghị **nhập tay trực tiếp 4 BOM** trên giao diện (~5 phút, tránh lỗi bảng gộp): tạo BOM cấp 2 `BTP-MB120` trước rồi 3 BOM TP; cả 3 TP thống nhất 3 công đoạn Cắt–Lắp ráp–Sơn (không gắn `WC-QC` vào BOM); đặt `Flexible Consumption = Allowed with warning` ở cấp BOM; mở *BoM Overview* của `BLV-120` xác nhận cấu trúc 2 cấp |
| 5 | Quy tắc tồn tối thiểu (`stock.warehouse.orderpoint`) | `05_Reordering_Rules` | 12 | Map theo `Internal Reference`; mở *Inventory → Operations → Replenishment*, xác nhận đủ 12 dòng Min/Max khớp sheet `07_Kiem_tra_Tong_hop` |
| 6 | Tồn kho đầu kỳ (`stock.quant`) | `06_Opening_Stock` | 12 NVL | Map theo `Internal Reference` tại `WH/Stock`; mở *Inventory → Reporting → Stock*, tổng số lượng khớp cột `Tồn đầu kỳ` và sheet `07_Kiem_tra_Tong_hop` |

## 3. Chủ đích thiết kế số liệu tồn đầu kỳ cho kịch bản kiểm thử (D7 & D9)
- **Đủ NVL cho đơn thông thường:** 10/12 NVL (ván MDF, ốc vít, sơn, bản lề…) có tồn đầu kỳ cao hơn mức `Min` để chạy thông luồng sản xuất ngay.
- **Chủ động đặt 2 NVL dưới mức `Min`:**
  - `NVL-NEP-PVC` (*Nẹp chỉ PVC 18mm*): tồn đầu kỳ `30`, `Min = 50`, `Max = 200`, bội số `50`, Lead time `2` ngày → chạy Replenishment tự sinh RFQ **`200 Mét`**.
  - `NVL-KHUNG-BLV` (*Khung chân sắt bàn BLV-120*): tồn đầu kỳ `5`, `Min = 20`, `Max = 60`, bội số `10`, Lead time `7` ngày → chạy Replenishment ngay tự sinh RFQ **`60 Bộ`** (hoặc **`70 Bộ`** nếu đã tạo trước đơn bán 10 `BLV-120` kéo dự báo xuống `-5`).
- **Mục đích:** kiểm chứng tự sinh **RFQ đúng đơn giá mua** (URD-13), trạng thái MO **Waiting → Ready** sau khi nhập hàng (URD-05, URD-10). Riêng kiểm thử `URD-09 AC2` (D9), tạm chuyển `Flexible Consumption` của `BOM-BLV-120` sang `Blocked` để chụp bằng chứng chặn cứng rồi trả lại `Allowed with warning`.

## 4. Biên bản kiểm tra lỗi định dạng (thử nghiệm URD-28 AC2)
Trước khi import chính thức ở D7, tạo 1 file thử gồm 2 dòng cố tình sai định dạng (ví dụ: sai tên Đơn vị tính hoặc giá âm), bấm nút **Test** của Odoo để xác nhận hệ thống báo đúng số dòng lỗi, chụp ảnh làm bằng chứng cho `URD-28 AC2`.
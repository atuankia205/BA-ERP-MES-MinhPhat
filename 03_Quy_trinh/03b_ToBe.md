# QUY TRÌNH TO-BE: Đơn hàng → Sản xuất → Giao hàng trên Odoo 18
### Dự án MP-ERP-01 – Công ty CP Nội thất Minh Phát (giả định)

- Sơ đồ BPMN có swimlane: [BPMN_ToBe.drawio](BPMN_ToBe.drawio). Mở bằng diagrams.net rồi xuất PNG như đã làm với As-Is.
- Bảng phân loại chi tiết: `..\04_Fit_Gap\04_Fit_Gap.xlsx`.

**Quy ước màu:** xanh dương = Odoo chuẩn tự động · cam = **Gap**, cần module `mes_production_log` · ô xanh lá = điểm đau P01–P08 đã được xử lý.

```mermaid
flowchart TD
    subgraph KD["Kinh doanh"]
        T2["Tạo và xác nhận đơn bán trên Odoo"]
        T14["Giao hàng, tra trạng thái đơn trên Odoo"]
    end
    subgraph SYS["Hệ thống Odoo"]
        T3["Tự sinh MO (MTO), tính NVL theo BOM"]
        T5["Tự sinh RFQ theo Min/Max và lead time"]
    end
    subgraph KH["Kế hoạch SX"]
        T4["Rà soát MO, kiểm tra tồn NVL"] --> D1{"Đủ NVL?"}
    end
    subgraph MH["Mua hàng"]
        T6["Xác nhận PO, gửi nhà cung cấp"]
    end
    subgraph KHO["Kho"]
        T7["Nhận hàng theo PO"]
        T8["Xuất NVL cho MO, cảnh báo vượt định mức"]
        T13["Hoàn tất MO, nhập thành phẩm"]
    end
    subgraph SX["Sản xuất"]
        T9["Work order: Cắt → Lắp ráp → Sơn"] --> T10["Cuối ca nhập Nhật ký sản xuất (MES)"]
        T12["Làm lại hoặc hủy, ghi lý do (MES)"]
    end
    subgraph QC["QC"]
        T11["Kiểm tra, ghi lỗi theo công đoạn (MES)"] --> D2{"Đạt?"}
    end
    subgraph QL["Quản đốc / Giám đốc"]
        T16["Xem báo cáo sản lượng, tỷ lệ lỗi (MES)"]
    end
    T2 --> T3 --> T4
    D1 -- Không --> T5 --> T6 --> T7 --> T8
    D1 -- Có --> T8
    T8 --> T9
    T10 --> T11
    T10 -.dữ liệu.-> T16
    D2 -- Không --> T12 --> T9
    D2 -- Đạt --> T13 --> T14
```

## 1. Mô tả từng bước To-Be

| Bước | Vai trò | Hoạt động | Chức năng Odoo | Điểm đau xử lý | Loại |
|---|---|---|---|---|---|
| 1 | Kinh doanh | Tạo và xác nhận đơn bán | Sales → Quotation → Confirm | – | Fit |
| 2 | Hệ thống | Tự sinh lệnh sản xuất (MO) theo route MTO + Manufacture, tính NVL theo BOM, có tham chiếu đơn bán | MO, BOM | P04 | Config |
| 3 | Kế hoạch | Rà soát MO, kiểm tra tồn NVL; xem đủ hay thiếu | Check availability | P05 | Fit |
| 4 | Hệ thống | Nếu thiếu: tự sinh RFQ theo quy tắc Min/Max và lead time nhà cung cấp | Replenishment, Reordering Rules | P02 | Config |
| 5 | Mua hàng | Xác nhận PO, gửi nhà cung cấp | Purchase | P02 | Fit |
| 6 | Kho | Nhận hàng theo PO, tồn kho cập nhật ngay | Receipt | P01 | Fit |
| 7 | Kho | Xuất NVL cho MO; cảnh báo nếu vượt định mức | MO, Flexible Consumption | P01, P03 | Config |
| 8 | Sản xuất | Bắt đầu các work order theo công đoạn Cắt → Lắp ráp → Sơn | Work Orders | P05 | Fit |
| 9 | Sản xuất | **Cuối ca nhập Nhật ký sản xuất:** đạt, lỗi, lý do lỗi, dừng máy | `mes_production_log` | P07, P08 | **Gap** |
| 10 | QC | Kiểm tra, ghi lỗi theo công đoạn trên hệ thống | `mes_production_log` | P06 | **Gap** |
| 11 | QC, Sản xuất | Đạt: chuyển tiếp. Không đạt: làm lại hoặc hủy (Scrap), ghi lý do | Scrap + MES | P06 | Config + Gap |
| 12 | Kho | Hoàn tất MO, nhập thành phẩm | Mark as Done | P01 | Fit |
| 13 | Kinh doanh | Giao hàng, tự xem trạng thái đơn, không gọi hỏi | Delivery Order, trạng thái SO/MO | P05 | Fit |
| 14 | Kế toán | Xuất hóa đơn (ngoài phạm vi: tích hợp MISA) | Invoicing (minh họa) | – | – |
| 15 | Quản đốc, Giám đốc | Xem báo cáo sản lượng, tỷ lệ lỗi theo ca, công đoạn, tuần | Pivot/Graph trên MES | P07 | **Gap** |

## 2. Thay đổi so với As-Is

| Khía cạnh | As-Is | To-Be |
|---|---|---|
| Lập lệnh sản xuất | Excel, tính tay, ~2 giờ/ngày | Tự sinh từ đơn bán, tính NVL theo BOM |
| Tồn kho | Phiếu tay, nhập Excel cuối ngày | Xuất, nhập trực tiếp trên hệ thống |
| Mua NVL | Gọi mua gấp khi hết | Đề xuất tự động theo Min/Max và lead time |
| Kiểm soát định mức | Không có | Cảnh báo khi tiêu hao vượt BOM |
| Báo cáo sản lượng | Nhắn Zalo cuối ca | Nhập trên hệ thống, xem ngay |
| Lỗi | Sổ tay, chỉ ghi lỗi cuối chuyền | Ghi theo công đoạn, ca, lý do chuẩn |
| Tiến độ đơn | Gọi điện hỏi | Tự xem trên Odoo |

## 3. Quy tắc nghiệp vụ chính (đầu vào cho URD và FRD)

| Mã | Quy tắc |
|---|---|
| BR01 | Mọi lệnh sản xuất của 3 sản phẩm chính được sinh từ đơn bán đã xác nhận (MTO) |
| BR02 | NVL chỉ xuất kho thông qua lệnh sản xuất, không xuất tự do |
| BR03 | Tiêu hao NVL vượt định mức hiển thị cảnh báo; NVL giá trị cao bị chặn |
| BR04 | Mỗi NVL mua ngoài có Vendor, lead time và quy tắc Min/Max |
| BR05 | Cho phép nhiều dòng nhật ký trong cùng một ca, công đoạn, MO; báo cáo cộng dồn; nhật ký có trạng thái Nháp → Đã xác nhận (chốt cuối ca) |
| BR06 | Nếu có sản phẩm lỗi thì bắt buộc chọn lý do lỗi |
| BR07 | Khi tổng (đạt + lỗi) vượt số lượng MO: cảnh báo mềm, bắt buộc ghi lý do, vẫn cho lưu; chặn cứng giá trị âm hoặc vượt ngưỡng (đề xuất 150%) |
| BR08 | Công nhân không có tài khoản; chỉ tổ trưởng và QC nhập liệu |
| BR09 | Tích hợp MISA nằm ngoài phạm vi |
| BR10 | Tách *Phiếu kiểm lỗi QC* khỏi *Nhật ký sản xuất* của Tổ trưởng; tỷ lệ lỗi chính thức lấy từ phiếu QC, số lỗi Tổ trưởng ghi chỉ là số sơ bộ để đối chiếu |

> BR05, BR07, BR10 là quyết định chốt ở D3 (xem URD mục 9), các ngưỡng còn chờ Quản đốc xác nhận (URD mục 8).

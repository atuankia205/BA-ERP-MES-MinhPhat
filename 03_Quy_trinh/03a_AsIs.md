# QUY TRÌNH AS-IS: Từ đơn hàng đến giao hàng
### Dự án MP-ERP-01 – Công ty CP Nội thất Minh Phát (giả định)

- File sơ đồ BPMN có swimlane (mở bằng draw.io / diagrams.net): [BPMN_AsIs.drawio](BPMN_AsIs.drawio). Khi mở nên xuất ra PNG (File → Export as → PNG) lưu cùng thư mục.
- Bản rút gọn bên dưới để xem nhanh trong tài liệu.

```mermaid
flowchart TD
    subgraph KD["Kinh doanh"]
        S(["Nhận đơn hàng"]) --> A2["Lập đơn bán Excel, gửi Zalo/email"]
        A11["Giao hàng, báo khách (tiến độ hỏi xưởng qua điện thoại)"]
    end
    subgraph KH["Kế hoạch SX"]
        A3["Tính nhu cầu NVL bằng Excel, đối chiếu tồn kho Excel"] --> A4["Lập lệnh sản xuất giấy"] --> D1{"Đủ NVL?"}
    end
    subgraph MH["Mua hàng"]
        A5["Gọi mua gấp NCC"]
    end
    subgraph KHO["Kho"]
        A5B["Nhận hàng, ghi sổ tay"] --> A6
        A6["Xuất NVL theo phiếu viết tay"] --> A6B["Cuối ngày nhập lại Excel"]
        A10["Nhập thành phẩm, ghi Excel"]
    end
    subgraph SX["Sản xuất"]
        A7["Cắt → Lắp ráp → Sơn"] --> A8["Cuối ca nhắn sản lượng Zalo"]
    end
    subgraph QC["QC"]
        A9["Kiểm tra cuối chuyền, ghi sổ tay"] --> D2{"Đạt?"}
    end
    subgraph KT["Kế toán"]
        A12["Xuất hóa đơn MISA"] --> E(["Kết thúc"])
    end
    A2 --> A3
    D1 -- Không --> A5 --> A5B
    D1 -- Có --> A6
    A6B --> A7
    A8 --> A9
    D2 -- "Không: làm lại" --> A7
    D2 -- Đạt --> A10 --> A11 --> A12
```

## 1. Mô tả từng bước

| Bước | Bộ phận | Hoạt động | Công cụ | Dữ liệu vào → ra | Điểm đau |
|---|---|---|---|---|---|
| 1 | Kinh doanh | Nhận đơn hàng từ khách (B2B) | Điện thoại, email | Yêu cầu khách → thông tin đơn | – |
| 2 | Kinh doanh | Lập đơn bán trên Excel, gửi kế hoạch qua Zalo hoặc email | Excel, Zalo | Thông tin đơn → file đơn bán | – |
| 3 | Kế hoạch | Tính nhu cầu NVL = số lượng × định mức; đối chiếu tồn kho từ file kho (số của hôm trước) | Excel | Đơn bán, định mức, tồn kho → nhu cầu NVL, đủ/thiếu | **P04, P01** |
| 4 | Kế hoạch | Lập lệnh sản xuất, in giấy, giao tổ trưởng | Excel, in giấy | Nhu cầu NVL → lệnh sản xuất | **P04** |
| 5 | Mua hàng | Nếu thiếu NVL: gọi nhà cung cấp mua gấp, giá cao hơn 5–8% | Điện thoại | Báo thiếu → đơn mua miệng | **P02** |
| 5b | Kho | Nhận hàng, đối chiếu phiếu giao, ghi sổ tay | Sổ tay | Phiếu giao → sổ nhập | P01 |
| 6 | Kho | Xuất NVL theo phiếu viết tay; tổ trưởng xin thêm thì vẫn xuất, ghi chú chung chung | Phiếu giấy | Lệnh SX → phiếu xuất | **P03** |
| 6b | Kho | Cuối ngày nhập lại phiếu vào Excel | Excel | Phiếu xuất → tồn kho | **P01** |
| 7 | Sản xuất | Thực hiện lần lượt Cắt – Pha phôi → Lắp ráp → Sơn – Hoàn thiện; bàn giao dở dang giữa các ca bằng miệng | – | NVL → sản phẩm | P08 |
| 8 | Sản xuất | Cuối ca tổ trưởng đếm, nhắn sản lượng vào nhóm Zalo | Zalo | Sản lượng ca → tin nhắn | **P07, P08** |
| 9 | QC | Kiểm tra cuối chuyền, ghi lỗi vào sổ (ngày, mã, loại lỗi), không ghi công đoạn gây lỗi | Sổ tay | Sản phẩm → đạt/lỗi | **P06** |
| 9b | QC, Sản xuất | Lỗi nhẹ: làm lại; lỗi nặng: hủy; không ghi chi tiết | – | Sản phẩm lỗi → làm lại/hủy | P06 |
| 10 | Kho | Nhập thành phẩm, ghi Excel | Excel | Thành phẩm → tồn kho | P01 |
| 11 | Kinh doanh | Giao hàng, báo khách; khi khách hỏi tiến độ phải gọi kế hoạch hoặc Quản đốc | Điện thoại | Phiếu giao → xác nhận | **P05** |
| 12 | Kế toán | Xuất hóa đơn trên MISA dựa phiếu giao hàng | MISA | Phiếu giao → hóa đơn | – |

## 2. Phân tích vấn đề và nguyên nhân gốc

| Mã | Vấn đề | Nguyên nhân trực tiếp | Nguyên nhân gốc | Hệ quả |
|---|---|---|---|---|
| P01 | Tồn kho NVL lệch ~8% | Phiếu viết tay, nhập Excel trễ, số liệu hôm trước | Không có hệ thống ghi nhận xuất/nhập tức thời | Quyết định mua và sản xuất dựa số sai |
| P02 | Thiếu NVL giữa ca (~6 lần/tháng) | Không có tồn tối thiểu, mua hàng bị động | Không có Min/Max, không tính đến lead time nhà cung cấp | Dừng sản xuất, mua gấp giá cao |
| P03 | Xuất vượt định mức không kiểm soát | Định mức nằm trong Excel, không đối chiếu với thực xuất | Không có BOM chuẩn gắn với lệnh sản xuất | Hao hụt vượt ~4% |
| P04 | Lập lệnh tốn ~2 giờ/ngày, dễ sai | Tính tay, cập nhật khi đơn đổi dễ bỏ sót | Lệnh sản xuất không liên kết với đơn bán và BOM | Sai số lượng NVL, tổ làm theo lệnh cũ |
| P05 | Không biết đơn đang ở đâu | Thông tin nằm trên Zalo và trong đầu từng người | Không có trạng thái đơn trên hệ thống | Mất 10–15 phút/lần trả lời khách |
| P06 | Không có thống kê lỗi theo công đoạn | QC ghi sổ tay, chỉ ghi lỗi cuối chuyền | Không có dữ liệu lỗi có cấu trúc | Không biết cải tiến khâu nào |
| P07 | Báo cáo sản lượng muộn | Tổng hợp thủ công từ tin nhắn | Không nhập liệu theo ca vào hệ thống | Báo cáo ngày trước có vào ~10:00 hôm sau |
| P08 | Không biết thời gian dừng máy | Không có nơi ghi | Không có quy trình ghi nhận dừng máy | Không có cơ sở cải tiến năng suất |

```mermaid
flowchart LR
    R1["Đơn bán, BOM, tồn kho nằm ở các nơi rời rạc"] --> P4["P04 Lập lệnh thủ công"]
    R1 --> P3["P03 Vượt định mức"]
    R2["Ghi nhận xuất/nhập không tức thời"] --> P1["P01 Tồn kho lệch"]
    P1 --> P2["P02 Thiếu NVL"]
    R3["Không có dữ liệu sản xuất có cấu trúc"] --> P6["P06 Không thống kê lỗi"]
    R3 --> P7["P07 Báo cáo muộn"]
    R3 --> P8["P08 Không biết dừng máy"]
    R3 --> P5["P05 Không biết tiến độ"]
```

> Ba nguyên nhân gốc: **(R1)** dữ liệu rời rạc, **(R2)** ghi nhận không tức thời, **(R3)** thiếu dữ liệu sản xuất có cấu trúc. Odoo giải quyết R1, R2 bằng tính năng chuẩn; R3 (đặc biệt P06–P08) cần module `mes_production_log`.

## 3. Cơ hội cải tiến (đầu vào cho To-Be ở D3)

| # | Cơ hội | Giải quyết |
|---|---|---|
| 1 | Đơn bán tự sinh lệnh sản xuất, tự tính NVL theo BOM | P04, P05 |
| 2 | Báo thiếu NVL ngay khi xác nhận lệnh; đề xuất mua theo Min/Max và lead time | P02 |
| 3 | Xuất kho trực tiếp trên hệ thống; cảnh báo khi vượt định mức | P01, P03 |
| 4 | Tổ trưởng ghi sản lượng đạt/lỗi, lý do lỗi, dừng máy theo ca và công đoạn | P06, P07, P08 |
| 5 | Kinh doanh và Giám đốc tự xem trạng thái đơn và báo cáo | P05, P07 |

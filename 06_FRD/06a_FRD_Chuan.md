# TÀI LIỆU ĐẶC TẢ CHỨC NĂNG (FRD) – PHẦN 1: CHỨC NĂNG CHUẨN ODOO
### Dự án MP-ERP-01 – Công ty CP Nội thất Minh Phát (giả định)

| Thông tin | Nội dung |
|---|---|
| Phiên bản | 1.1 (đã rà soát D5) |
| Ngày | 30/11/2026 |
| Người soạn | Nguyễn Anh Tuấn – BA |
| Người phê duyệt (giả định) | Bà Nguyễn Thị Lan – Quản đốc xưởng |
| Phạm vi tài liệu | 9 chức năng dùng chuẩn hoặc cấu hình Odoo 18 (FN-01 đến FN-09). Phần module `mes_production_log` (nhật ký sản xuất, phiếu kiểm QC, báo cáo, phân quyền) nằm ở **FRD phần 2 (D6)** |
| Tài liệu liên quan | URD v1.2, Fit-Gap, To-Be (BR01–BR10) |

> [!NOTE]
> Giao diện Odoo trong ảnh minh họa dùng **tiếng Anh**, và dữ liệu là dữ liệu demo (sản phẩm "Table"). Tên menu, nút, trường trong tài liệu ghi tiếng Anh theo giao diện, kèm giải thích tiếng Việt. Dữ liệu thật của Minh Phát sẽ nhập ở D7.

## 1. Tổng quan

### 1.1 Bảng chức năng và truy vết

| Mã | Chức năng | URD | Fit-Gap | Loại | Actor chính |
|---|---|---|---|---|---|
| FN-01 | Khai báo dữ liệu gốc sản xuất: BOM 2 cấp, Work Center, công đoạn | URD-06, 07 | R01, R02 | Config | Quản đốc, Kế hoạch |
| FN-02 | Tạo lệnh sản xuất tự động từ đơn bán (MTO) | URD-01, 02, 03 | R03, R06, R11 | Config | Kinh doanh, Kế hoạch |
| FN-03 | Xác nhận MO, tính nhu cầu NVL, kiểm tra tồn | URD-04, 05 | R04, R05 | Fit | Kế hoạch |
| FN-04 | Xuất NVL cho MO và cảnh báo vượt định mức | URD-08, 09, 11 | R07, R08 | Fit + Config | Thủ kho |
| FN-05 | Thực hiện work order theo công đoạn | URD-02, 07 | R02, R11 | Fit | Tổ trưởng |
| FN-06 | Hoàn tất MO, nhập thành phẩm, giao hàng | URD-12, 30 | R12, R13 | Fit | Thủ kho, Kinh doanh |
| FN-07 | Quy tắc tồn tối thiểu và tự sinh RFQ | URD-13 | R10 | Config | Mua hàng |
| FN-08 | Nhận hàng theo đơn mua | URD-10, 14 | R09 | Fit | Thủ kho, Mua hàng |
| FN-09 | Theo dõi danh sách lệnh sản xuất trễ hạn | URD-26 | R20 | Config | Giám đốc, Quản đốc |

**URD chưa có trong tài liệu này:** URD-15 đến URD-25 (module MES và báo cáo), URD-27 (phân quyền), URD-28 (import dữ liệu, D6), URD-29 (sao lưu, D7).

### 1.2 Đối tượng dữ liệu chuẩn của Odoo được sử dụng

| Đối tượng | Tên kỹ thuật | Dùng trong |
|---|---|---|
| Sản phẩm | `product.template` | FN-01 đến FN-08 |
| Định mức NVL (BOM) | `mrp.bom`, `mrp.bom.line` | FN-01, FN-03 |
| Trung tâm sản xuất | `mrp.workcenter` | FN-01, FN-05 |
| Lệnh sản xuất (MO) | `mrp.production` | FN-02 đến FN-06 |
| Work order | `mrp.workorder` | FN-05 |
| Đơn bán | `sale.order` | FN-02 |
| Quy tắc tồn tối thiểu | `stock.warehouse.orderpoint` | FN-07 |
| Đơn mua (RFQ/PO) | `purchase.order` | FN-07, FN-08 |
| Phiếu kho | `stock.picking` | FN-04, FN-06, FN-08 |

### 1.3 Vòng đời của lệnh sản xuất (theo quan sát ở D1)

```mermaid
stateDiagram-v2
    [*] --> Draft
    Draft --> Confirmed: Confirm
    Confirmed --> InProgress: Start
    InProgress --> ToClose: Hoàn tất mọi work order
    ToClose --> Done: Produce / Mark as Done
    Confirmed --> Cancelled: Cancel
    InProgress --> Cancelled: Cancel
    Done --> [*]
```

Trạng thái *MO Readiness* chạy song song: **Waiting** (thiếu NVL) → **Ready** (đủ NVL, đã giữ chỗ).

### 1.4 Cấu hình hệ thống bắt buộc (tổng hợp từ các chức năng)

| # | Cấu hình | Menu | Dùng cho |
|---|---|---|---|
| C1 | Bật Work Orders | Manufacturing → Configuration → Settings | FN-01, FN-05 |
| C2 | Bật Multi-Step Routes | Inventory → Configuration → Settings | FN-02 |
| C3 | Unarchive route *Replenish on Order (MTO)* | Inventory → Configuration → Routes → Filters → Archived | FN-02 |
| C4 | Bật Units of Measure | Inventory → Configuration → Settings | FN-01 |
| C5 | Giữ **Lot/Serial tracking tắt** cho mọi sản phẩm | Product → tab Inventory | Ngoài phạm vi |

---

## FN-01. Khai báo dữ liệu gốc sản xuất

| Mục | Nội dung |
|---|---|
| **Truy vết** | URD-06, URD-07 · R01, R02 · BR01 |
| **Actor** | Quản đốc (duyệt), Kế hoạch (nhập). BA nhập ban đầu qua import ở D7 |
| **Menu** | Manufacturing → Products → Bills of Materials; Manufacturing → Configuration → Work Centers |
| **Điều kiện trước** | C1, C4 đã bật; sản phẩm NVL, bán thành phẩm, thành phẩm đã tạo |
| **Kết quả** | BOM của 3 thành phẩm và 1 bán thành phẩm; 4 work center |

### Trường dữ liệu BOM (theo ảnh `02_bom_structure.png`)

![BOM của sản phẩm Table](../08_Odoo_Config/screenshots/D1/02_bom_structure.png)

| Trường (Odoo) | Tiếng Việt | Bắt buộc | Quy tắc cho Minh Phát |
|---|---|---|---|
| Product | Sản phẩm | Có | Chỉ 3 thành phẩm (BLV-120, GVP-01, THS-02) và 1 bán thành phẩm (Mặt bàn) |
| Quantity / UoM | Số lượng cơ sở / đơn vị | Có | 1,00 Cái cho mọi BOM |
| BoM Type | Loại BOM | Có | **Manufacture this product** (không dùng Kit) |
| Components | Danh sách NVL | Có | Mỗi dòng: NVL và số lượng trên 1 đơn vị thành phẩm |
| Operations | Công đoạn | Có | Thứ tự Cắt → Lắp ráp → Sơn; mỗi dòng gán Work Center và thời gian dự kiến |
| Miscellaneous → Flexible Consumption | Tiêu hao linh hoạt | Có | **Allowed with warning** (xem FN-04) |
| Reference | Mã tham chiếu | Không | Mã BOM nội bộ, ví dụ `BOM-BLV-120` |

### Luồng chính
1. Kế hoạch tạo sản phẩm bán thành phẩm "Mặt bàn" (loại Goods, gán route **Replenish on Order (MTO)** và **Manufacture** để khi sinh MO thành phẩm thì tự sinh MO con cho bán thành phẩm), tạo BOM riêng với NVL và công đoạn Cắt.
2. Kế hoạch tạo BOM cho BLV-120: thành phần gồm **Mặt bàn** (bán thành phẩm), khung chân, ốc vít; công đoạn Lắp ráp, Sơn.
3. Quản đốc rà soát danh sách NVL và số lượng, xác nhận (phê duyệt ngoài hệ thống, ghi vào chatter của BOM).
4. Khai báo 4 Work Center: *Cắt – Pha phôi*, *Lắp ráp*, *Sơn – Hoàn thiện*, *QC cuối chuyền* (`WC-QC`). Với mỗi Work Center, đặt Capacity, Time Efficiency, Cost per hour (có thể để 0 vì ngoài phạm vi giá thành), Setup Time và lịch làm việc theo 2 ca (06:00–14:00, 14:00–22:00).

### Luồng thay thế
- **A1:** Sản phẩm có nhiều biến thể (màu): ngoài phạm vi; mỗi mã là một sản phẩm riêng.
- **A2:** NVL dùng chung cho nhiều BOM: tạo 1 lần ở sản phẩm, dùng lại.

### Quy tắc nghiệp vụ
- **BR01:** MO chỉ sinh từ BOM đã khai báo.
- Không lưu BOM trùng cho cùng một sản phẩm; nếu cần thay đổi định mức, sửa BOM và ghi lý do vào chatter.
- Sửa BOM chỉ cho nhóm Quản đốc và Kế hoạch (cấu hình quyền ở D6).

![Work Center](../08_Odoo_Config/screenshots/D1/03_work_center_config.png)

**Kiểm thử gợi ý:** URD-06 AC1–3; URD-07 AC1.

---

## FN-02. Tạo lệnh sản xuất tự động từ đơn bán (MTO)

| Mục | Nội dung |
|---|---|
| **Truy vết** | URD-01, URD-02, URD-03 · R03, R06, R11 · BR01 |
| **Actor** | Kinh doanh (tạo đơn), Kế hoạch (nhận MO) |
| **Menu** | Sales → Orders → Quotations |
| **Điều kiện trước** | C2, C3 đã bật; mỗi thành phẩm đã gán đồng thời 2 route **Replenish on Order (MTO)** và **Manufacture** (tab Inventory của sản phẩm); đã có BOM |
| **Kết quả** | MO ở trạng thái Confirmed, Source = mã đơn bán |

![Route MTO bị ẩn mặc định](../08_Odoo_Config/screenshots/D1/01_unarchive_mto_route.png)

### Luồng chính
1. Kinh doanh tạo báo giá, chọn khách hàng, thêm dòng sản phẩm (BLV-120, GVP-01 hoặc THS-02) và số lượng.
2. Kinh doanh bấm **Confirm**.
3. Hệ thống tự tạo MO cho mỗi dòng có route MTO + Manufacture, số lượng bằng số lượng đặt, **Source** ghi mã đơn bán, BOM mặc định của sản phẩm.
4. Trên đơn bán xuất hiện nút thông minh tới MO (và phiếu giao hàng).
5. Kinh doanh theo dõi MO và trạng thái ngay từ đơn bán (URD-02).

![Đơn bán sinh MO](../08_Odoo_Config/screenshots/D1/06_so_to_mo_mto.png)

### Luồng thay thế (theo kiểm chứng D3)

| Mã | Tình huống | Hành vi Odoo (đã kiểm chứng) | Hành động của người dùng |
|---|---|---|---|
| A1 | **Tăng** số lượng đơn (3 → 5) | Giữ MO cũ (3), **tự tạo MO mới** cho phần tăng (2), cả hai Confirmed | Kế hoạch xử lý MO mới như bình thường |
| A2 | **Giảm** số lượng đơn (5 → 2) | Phiếu giao hàng tự giảm; **MO không tự giảm**. Cột Next Activity báo Overdue kèm cảnh báo Exception gắn phiếu xuất | Kế hoạch mở MO, sửa hoặc hủy MO thủ công, ghi lý do vào chatter (xem SOP) |
| A3 | **Hủy** đơn | Phiếu giao hàng tự Cancelled; **MO không tự hủy**, không có cảnh báo rõ | Kế hoạch hủy MO liên quan thủ công, ghi lý do vào chatter |
| A4 | Sản phẩm không thuộc 3 sản phẩm MTO | Không sinh MO | Không áp dụng |

### SOP phối hợp Kinh doanh – Kế hoạch (cho A2, A3)
1. Khi khách giảm số lượng hoặc hủy đơn, Kinh doanh **sửa/hủy đơn trên Odoo trước**, sau đó nhắn mã đơn bán và nội dung thay đổi cho Kế hoạch qua kênh nội bộ (vì thông báo `Exception` của Odoo chỉ báo lỗi kỹ thuật chung chung trên phiếu xuất, không nêu rõ lý do).
2. Kế hoạch mỗi sáng mở `Manufacturing → Operations → Manufacturing Orders`, lọc các MO có **`Next Activity` trễ (`Overdue` / `Warning`)** để rà soát; đồng thời đối chiếu thêm các đơn bán chuyển trạng thái `Cancelled` trong ngày.
3. Trước khi xử lý, luôn lọc danh sách MO theo **`Source = mã đơn bán`** (hoặc mở từ nút thông minh **Sale** trên MO) để xử lý đủ **toàn bộ các MO** thuộc đơn đó (tránh bỏ sót khi 1 đơn từng tăng số lượng sinh ra nhiều MO). Với MO chưa Start: giảm số lượng hoặc bấm **Cancel**; với MO đã Start: báo Quản đốc quyết định (hoàn tất phần đã làm hoặc Scrap).
4. Ghi lý do và người quyết định vào **Log note** (Chatter) của từng MO, sau đó bấm **`Mark Done`** trên dòng `Exception` ở mục *Planned Activities* để đóng cảnh báo.

> [!WARNING]
> Rủi ro: nếu Kế hoạch bỏ sót, MO vẫn Confirmed và có thể gây sản xuất thừa (R06). Giảm thiểu bằng bước kiểm tra hằng ngày trong SOP và test case UAT riêng.

### Quy tắc nghiệp vụ
- **BR01:** mọi MO của 3 sản phẩm chính sinh từ đơn bán đã xác nhận.
- Không tạo MO thủ công cho 3 sản phẩm này, trừ trường hợp làm lại do lỗi và phải có lý do trong chatter.

**Kiểm thử gợi ý:** URD-01 AC1–2; URD-02 AC1–2; URD-03 AC1–3.

---

## FN-03. Xác nhận MO, tính nhu cầu NVL và kiểm tra tồn

| Mục | Nội dung |
|---|---|
| **Truy vết** | URD-04, URD-05 · R04, R05 |
| **Actor** | Kế hoạch |
| **Menu** | Manufacturing → Operations → Manufacturing Orders |
| **Điều kiện trước** | MO ở trạng thái Draft (tạo thủ công) hoặc Confirmed (tạo từ đơn bán) |
| **Kết quả** | Danh sách NVL cần dùng, trạng thái Ready hoặc Waiting |

### Trường dữ liệu chính trên MO (theo ảnh `06_so_to_mo_mto.png`)

| Trường (Odoo) | Tiếng Việt | Nguồn |
|---|---|---|
| Product | Thành phẩm | Từ dòng đơn bán |
| Quantity / To Produce | Số lượng cần sản xuất | Từ đơn bán |
| Bill of Material | BOM áp dụng | Mặc định theo sản phẩm |
| Scheduled Date / Scheduled End | Ngày bắt đầu, kết thúc dự kiến | Mặc định theo thời gian công đoạn; Kế hoạch chỉnh |
| Component Status | Trạng thái NVL | Available, Not Available |
| Responsible | Người phụ trách | Kế hoạch gán |
| Components: To Consume | Số NVL cần dùng | = số lượng MO × định mức BOM |
| Components: Quantity | Số NVL đã giữ chỗ | Cập nhật theo tồn kho |

### Luồng chính
1. Kế hoạch mở MO (Confirmed), kiểm tra **Component Status**.
2. Hệ thống tính **To Consume** của từng NVL bằng số lượng MO nhân định mức; ví dụ 3 bàn thì ốc vít: 3 × 10 = 30; chân bàn: 3 × 4 = 12 (ảnh minh họa).
3. Kế hoạch bấm **Check availability**; hệ thống giữ chỗ NVL có sẵn.
4. Nếu đủ NVL: MO chuyển **Ready**. Nếu thiếu: MO **Waiting**; dòng NVL thiếu hiển thị số lượng chưa giữ chỗ được.
5. Với NVL thiếu, quy tắc tồn tối thiểu (FN-07) đã tự sinh RFQ; Kế hoạch báo Mua hàng ưu tiên.

### Luồng thay thế
- **A1:** NVL thiếu nhưng đã có đơn mua đang về: Kế hoạch xem **Forecasted** của NVL để dời ngày dự kiến bắt đầu.
- **A2:** Cần bỏ giữ chỗ: bấm **Unreserve**.
- **A3:** Cần dừng lệnh: bấm **Cancel**, ghi lý do vào chatter.

### Quy tắc nghiệp vụ
- Số NVL cần dùng luôn tính theo BOM tại thời điểm xác nhận MO; đổi BOM sau đó không tự cập nhật MO đã xác nhận.
- MO ở trạng thái Waiting vẫn được phép Start nếu Quản đốc quyết định, nhưng phải ghi lý do.

**Kiểm thử gợi ý:** URD-04 AC1; URD-05 AC1–2.

---

## FN-04. Xuất NVL cho MO và cảnh báo vượt định mức

| Mục | Nội dung |
|---|---|
| **Truy vết** | URD-08, URD-09, URD-11 · R07, R08 · BR02, BR03 |
| **Actor** | Thủ kho (xuất), Quản đốc (xem cảnh báo) |
| **Menu** | Manufacturing → Operations → Manufacturing Orders; Inventory → Products |
| **Điều kiện trước** | MO Ready; BOM đặt Flexible Consumption |
| **Kết quả** | Tồn NVL giảm ngay; số NVL đã dùng (Consumed) ghi trên MO |

### Luồng chính
1. Thủ kho mở MO ở trạng thái Ready (hoặc nhận danh sách NVL cần xuất từ MO).
2. Thủ kho giao NVL cho tổ trưởng theo số **To Consume**, cột **Quantity** hiển thị số đã giữ chỗ.
3. Khi MO bắt đầu sản xuất (**Start**), NVL được tính là đã dùng. Số lượng thực tế ghi ở cột **Consumed**; mặc định bằng số cần dùng theo BOM.
4. Khi MO hoàn tất, hệ thống trừ tồn kho NVL đúng số lượng **Consumed**.
5. Thủ kho và Kế hoạch xem **On Hand** và **Forecasted** của NVL ở Inventory → Products để biết tồn thực tế và dự báo (URD-11).

### Cảnh báo vượt định mức (R08)
6. Nếu số **Consumed** của một NVL **lớn hơn** To Consume, hệ thống xử lý theo BOM:

| Giá trị Flexible Consumption | Hành vi | Áp dụng cho |
|---|---|---|
| Allowed | Không cảnh báo (mặc định của Odoo) | **Không dùng** |
| **Allowed with warning** | Hiện hộp thoại *Consumption Warning* khi xác nhận, người dùng vẫn tiếp tục được | Mọi NVL thông thường |
| Blocked | Không cho xác nhận | Áp dụng ở **cấp BOM** đối với các BOM chứa NVL giá trị cao (ván nhập khẩu, sơn đặc biệt, khung sắt – thuộc tính Flexible Consumption trong Odoo thiết lập trên BOM) |

![Cảnh báo tiêu hao vượt định mức](../08_Odoo_Config/screenshots/D1/08_flexible_consumption_warning.png)

### Luồng thay thế
- **A1:** NVL hỏng giữa chừng, cần xuất thêm: tăng Consumed, hệ thống cảnh báo; người dùng ghi lý do vào chatter (ví dụ *cắt sai kích thước*).
- **A2:** NVL hỏng không dùng nữa: dùng nút **Scrap** trên MO; ngoài phạm vi: gắn công đoạn (xem Gap R17).
- **A3:** Xuất tự do ngoài MO: không cho phép (BR02); NVL chỉ xuất qua MO.

### Quy tắc nghiệp vụ
- **BR02:** NVL chỉ xuất kho thông qua lệnh sản xuất.
- **BR03:** tiêu hao vượt định mức hiển thị cảnh báo; NVL giá trị cao bị chặn.
- Chỉ Thủ kho và Quản đốc được sửa số lượng Consumed.

> [!NOTE]
> Kho dùng quy trình **một bước** (lấy NVL tại MO). Không bật Multi-Step cho NVL (ngoài phạm vi), nên không có phiếu *Pick Components* riêng. Trong quy trình một bước, tồn dự báo (**Forecasted**) giảm ngay khi giữ chỗ (Ready), còn tồn thực tế (**On Hand**) giảm ngay khi MO hoàn tất (Mark as Done).

**Kiểm thử gợi ý:** URD-08 AC1–2; URD-09 AC1–2; URD-11 AC1.

---

## FN-05. Thực hiện work order theo công đoạn

| Mục | Nội dung |
|---|---|
| **Truy vết** | URD-02, URD-07 · R02, R11 |
| **Actor** | Tổ trưởng |
| **Menu** | Manufacturing → Operations → Work Orders |
| **Điều kiện trước** | MO đã Confirmed; C1 đã bật; BOM có Operations |
| **Kết quả** | Mỗi công đoạn có trạng thái và thời lượng thực tế |

### Luồng chính
1. Khi MO được xác nhận, hệ thống tạo work order cho từng công đoạn theo thứ tự Cắt → Lắp ráp → Sơn (mỗi work order gắn Work Center và Expected Duration).
2. Tổ trưởng mở work order của tổ mình, bấm **Start**; hệ thống đếm thời gian thực (Real Duration) và chuyển MO sang **In Progress**.
3. Khi xong, tổ trưởng bấm **Done**; work order chuyển **Finished**.
4. Khi mọi work order **Finished**, MO chuyển **To Close** (ảnh minh họa).
5. Kinh doanh, Quản đốc xem tiến độ theo từng công đoạn trên MO, tab **Work Orders**.

![Work order và trạng thái MO](../08_Odoo_Config/screenshots/D1/04_work_order_tracking.png)

### Trường dữ liệu work order (theo ảnh)

| Trường | Tiếng Việt |
|---|---|
| Operation | Công đoạn |
| Work Center | Trung tâm sản xuất |
| Product | Sản phẩm |
| Quantity Remaining | Số lượng còn lại |
| Expected Duration | Thời lượng dự kiến |
| Real Duration | Thời lượng thực tế |
| Status | Pending, Ready, In Progress, Finished |

### Giới hạn đã kiểm chứng (là cơ sở của Gap)
- Real Duration ghi theo **tài khoản đăng nhập**, không có **ca**, **công nhân trực tiếp**, **sản lượng đạt/lỗi** → xử lý bằng *Nhật ký sản xuất* (FRD phần 2, URD-15).
- Dừng máy: Block/Unblock của Odoo không gắn work order → xử lý trong *Nhật ký sản xuất* (URD-17).

### Quy tắc nghiệp vụ
- Công đoạn sau chỉ Start được khi công đoạn trước đã Finished (theo thứ tự BOM).
- Tổ trưởng chỉ thao tác work order thuộc Work Center của tổ mình (cấu hình ở D6).

**Kiểm thử gợi ý:** URD-02 AC2; URD-07 AC1.

---

## FN-06. Hoàn tất MO, nhập thành phẩm và giao hàng

| Mục | Nội dung |
|---|---|
| **Truy vết** | URD-12, URD-30 · R12, R13 |
| **Actor** | Thủ kho, Kinh doanh, Kế toán |
| **Menu** | Manufacturing → Operations → Manufacturing Orders; Inventory → Operations → Deliveries; Sales |
| **Điều kiện trước** | MO ở trạng thái To Close |
| **Kết quả** | Tồn thành phẩm tăng khi MO Done, giảm khi giao hàng; hóa đơn minh họa |

### Luồng chính
1. Thủ kho mở MO **To Close**, kiểm tra số lượng thành phẩm đạt, bấm **Produce** (Mark as Done).
2. Hệ thống: trừ tồn NVL đúng số Consumed; tăng tồn thành phẩm tại WH/Stock đúng số lượng sản xuất; MO chuyển **Done**.
3. Kinh doanh mở phiếu giao hàng (Delivery) của đơn bán, kiểm tra số lượng.
4. Thủ kho bấm **Validate**; tồn thành phẩm giảm đúng số lượng giao; phiếu **Done**.
5. Kinh doanh hoặc Kế toán tạo hóa đơn từ đơn bán (**Create Invoice**) ở mức minh họa, số lượng và đơn giá khớp đơn bán (URD-30).

### Luồng thay thế
- **A1: Giao hàng một phần:** Validate phiếu giao với số lượng thực xuất; Odoo đề nghị tạo phần còn lại (backorder). Dự án chọn **tạo backorder**.
- **A2: MO làm dở:** khi bấm Produce với số lượng nhỏ hơn kế hoạch, Odoo hỏi tạo backorder; dự án chọn tạo backorder để phần còn lại tiếp tục sản xuất.
- **A3: Sản phẩm chưa đạt QC:** không được Produce cho đến khi phiếu kiểm của QC đạt (kiểm soát bằng quy trình; ràng buộc kỹ thuật xem FRD phần 2 nếu quyết định thêm).

### Quy tắc nghiệp vụ
- Phiếu giao hàng chỉ ghi số lượng thực xuất; không giao vượt tồn thành phẩm.
- Hóa đơn chỉ minh họa luồng; **tích hợp MISA ngoài phạm vi (BR09)**.
- Không bật Lot/Serial.

**Kiểm thử gợi ý:** URD-12 AC1–2; URD-30 AC1.

---

## FN-07. Quy tắc tồn tối thiểu và tự sinh RFQ

| Mục | Nội dung |
|---|---|
| **Truy vết** | URD-13 · R10 · BR04 |
| **Actor** | Mua hàng, Kế hoạch |
| **Menu** | Inventory → Operations → Replenishment; Purchase → Orders → Requests for Quotation |
| **Điều kiện trước** | NVL mua ngoài có Vendor (tab Purchase của sản phẩm) kèm thời gian giao hàng; route **Buy** bật; tồn kho theo dõi theo số lượng |
| **Kết quả** | RFQ tự sinh khi dự báo thấp hơn Min |

### Dữ liệu cấu hình theo NVL (BR04)

| Thuộc tính | Vị trí | Giá trị ví dụ |
|---|---|---|
| Vendor | Product → tab Purchase | Nhà cung cấp mặc định, giá mua |
| Delivery Lead Time | Dòng vendor | MDF 5 ngày, khung sắt 7, sơn 2, ốc vít 1 |
| Route | Product → tab Inventory | **Buy** |
| Reordering rule: Min | Replenishment | Ví dụ ván MDF: 20 |
| Reordering rule: Max | Replenishment | Ví dụ ván MDF: 100 |
| Trigger | Reordering rule | Auto (chạy theo lịch) hoặc Manual |

Bảng Min/Max đầy đủ của 3 sản phẩm sẽ lập ở **D6 (mẫu import)** dựa trên định mức và lead time.

### Luồng chính
1. Hệ thống (lịch chạy hằng ngày) hoặc Mua hàng bấm **Run Scheduler** ở màn hình Replenishment.
2. Với mỗi NVL có **tồn dự báo thấp hơn Min**, hệ thống tính số lượng cần mua để đưa tồn dự báo lên **Max**.
3. Hệ thống tạo **RFQ** cho nhà cung cấp mặc định với số lượng đó, ngày dự kiến theo lead time (ảnh minh họa: RFQ P00012 mua 50 Table Top).
4. Mua hàng mở RFQ, kiểm tra giá và số lượng, bấm **Confirm Order** để thành đơn mua (Purchase Order), hoặc **Send by Email** để gửi nhà cung cấp.
5. Chuyển sang FN-08 khi hàng về.

![RFQ tự sinh theo quy tắc tồn tối thiểu](../08_Odoo_Config/screenshots/D1/07_reordering_rfq.png)

### Luồng thay thế
- **A1:** NVL chưa có Vendor: hệ thống không sinh RFQ; Mua hàng phải khai báo Vendor trước (kiểm tra ở bước chuyển dữ liệu D7).
- **A2:** Nhu cầu đột xuất cho một đơn lớn: Mua hàng tạo RFQ thủ công.
- **A3:** Nhà cung cấp thay đổi giá: sửa đơn giá trong RFQ trước khi xác nhận.

### Quy tắc nghiệp vụ
- **BR04:** mỗi NVL mua ngoài có Vendor, lead time và quy tắc Min/Max.
- Mua hàng phải rà soát RFQ trước khi xác nhận, không tự xác nhận hàng loạt.

**Kiểm thử gợi ý:** URD-13 AC1–2.

---

## FN-08. Nhận hàng theo đơn mua

| Mục | Nội dung |
|---|---|
| **Truy vết** | URD-10, URD-14 · R09 |
| **Actor** | Thủ kho, Mua hàng |
| **Menu** | Inventory → Operations → Receipts |
| **Điều kiện trước** | Đơn mua đã **Confirm Order**; phiếu nhập kho (Receipt) tự sinh |
| **Kết quả** | Tồn NVL tăng; đơn mua cập nhật số lượng đã nhận |

### Luồng chính
1. Mua hàng bấm **Confirm Order** trên RFQ; đơn thành **Purchase Order**, hệ thống tự tạo phiếu nhập kho.
2. Khi hàng về, Thủ kho mở phiếu nhập kho, đối chiếu **số lượng thực nhận** với số lượng đặt, điền vào cột **Quantity**.
3. Thủ kho bấm **Validate**; tồn kho NVL tăng ngay (không nhập lại Excel cuối ngày, giải quyết P01).
4. Mua hàng xem trên đơn mua cột *Received* cập nhật theo số thực nhận.

### Luồng thay thế
- **A1: Nhận thiếu:** Validate với số lượng thực nhận; chọn **tạo backorder** để chờ phần còn lại.
- **A2: Nhận thừa:** nhập số thực nhận; Mua hàng quyết định nhận hoặc trả (ghi lý do vào chatter).
- **A3: Hàng sai quy cách:** không Validate; Mua hàng liên hệ nhà cung cấp.

### Quy tắc nghiệp vụ
- Chỉ nhận hàng khi có đơn mua đã xác nhận.
- Tồn kho chỉ thay đổi khi phiếu nhập được **Validate**.

**Kiểm thử gợi ý:** URD-10 AC1; URD-14 AC1.

---

## FN-09. Theo dõi danh sách lệnh sản xuất trễ hạn

| Mục | Nội dung |
|---|---|
| **Truy vết** | URD-26 · R20 |
| **Actor** | Giám đốc, Quản đốc, Kế hoạch |
| **Menu** | Manufacturing → Operations → Manufacturing Orders |
| **Điều kiện trước** | Các MO đã được lập lịch (`Scheduled Date`) |
| **Kết quả** | Danh sách các MO đã quá hạn nhưng chưa hoàn tất |

### Luồng chính
1. Giám đốc hoặc Quản đốc mở danh sách Manufacturing Orders.
2. Trên thanh tìm kiếm (Search Bar), chọn bộ lọc **Late** (hoặc lọc thêm theo trạng thái chưa Done/Cancelled).
3. Hệ thống hiển thị toàn bộ MO có `Scheduled Date` nhỏ hơn thời điểm hiện tại và trạng thái chưa hoàn tất (`Confirmed`, `In Progress`, `To Close`).
4. Người dùng có thể nhóm theo sản phẩm hoặc người phụ trách (`Group By`) để đôn đốc xử lý, hoặc lưu bộ lọc vào *Favorites* để xem nhanh mỗi sáng.

### Quy tắc nghiệp vụ
- Kế hoạch bắt buộc cập nhật `Scheduled Date` khớp cam kết giao hàng trên đơn bán để cảnh báo trễ hạn phản ánh đúng thực tế.

**Kiểm thử gợi ý:** URD-26 AC1.

---

## 2. Tổng hợp giới hạn (đầu vào cho FRD phần 2)

| Giới hạn | Quan sát | Xử lý ở D6 |
|---|---|---|
| Work order không có ca, công nhân, sản lượng đạt/lỗi | `04_work_order_tracking.png` | Model *Nhật ký sản xuất* (URD-15, 16) |
| Scrap chỉ gắn MO, không gắn công đoạn và ca | `05_mo_scrap_limitation.png` | Model *Phiếu kiểm lỗi QC* (URD-20 đến 22) |
| Báo cáo chuẩn không có sản lượng, lỗi theo ca và công đoạn | `09_mrp_reporting_gap.png` | Báo cáo trên 2 model (URD-24, 25) |
| Block/Unblock không gắn work order, không có ca | Kiểm chứng D3 (R16) | Dừng máy trong nhật ký (URD-17) |
| MO không tự cập nhật khi giảm hoặc hủy đơn | Kiểm chứng D3 (R06) | SOP ở FN-02 |

## 3. Phê duyệt

| Vai trò | Họ tên | Chữ ký, ngày |
|---|---|---|
| Quản đốc (Process Owner) | Bà Nguyễn Thị Lan | |
| Giám đốc (Sponsor) | Ông Trần Văn Minh | |
| BA | Nguyễn Anh Tuấn | |

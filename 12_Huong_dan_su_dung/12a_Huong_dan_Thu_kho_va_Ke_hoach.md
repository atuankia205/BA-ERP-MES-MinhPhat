# HƯỚNG DẪN SỬ DỤNG HỆ THỐNG ODOO 18 – DÀNH CHO THỦ KHO & KẾ HOẠCH SẢN XUẤT
### Dự án MP-ERP-01 – Công ty CP Nội thất Minh Phát (giả định)

| Thông tin | Nội dung |
|---|---|
| Phiên bản | 1.0 (Bản bàn giao sau nghiệm thu UAT) |
| Ngày phát hành | 04/12/2026 |
| Người biên soạn | Nguyễn Anh Tuấn – Business Analyst |
| Đối tượng áp dụng | Thủ kho (Chị Lê Thu Hà), Nhân viên Kế hoạch SX (Anh Phạm Đức Hải), Nhân viên Mua hàng (Anh Hoàng Minh Đức) |
| Địa chỉ hệ thống | `http://localhost:8069` (Database: `minhphat_prod`) |

---

## 1. Quy trình tổng quan từ Đơn bán đến Giao hàng
1. Kinh doanh xác nhận Đơn bán (SO) cho 3 sản phẩm MTO (`BLV-120`, `GVP-01`, `THS-02`) → hệ thống **tự động sinh Lệnh sản xuất (MO)** (riêng `BLV-120` sinh đồng thời MO cha và MO con `BTP-MB120`).
2. Kế hoạch kiểm tra tồn NVL trên MO (`Check availability`). Nếu thiếu NVL, hệ thống tự đề xuất mua (**RFQ**) theo quy tắc Min/Max.
3. Mua hàng xác nhận **PO** → Thủ kho **nhận hàng (Receipt)** → tồn kho tăng ngay lập tức.
4. Thủ kho xuất NVL cho MO theo định mức BOM → Xưởng sản xuất → Thủ kho hoàn tất MO (**Produce All**) nhập thành phẩm → xuất phiếu giao hàng (**Delivery**).

> [!IMPORTANT]
> **Nguyên tắc vàng (BR02):** Mọi NVL chỉ xuất kho thông qua Lệnh sản xuất (MO), **không viết phiếu tay rời và không nhập lại Excel cuối ngày**. Trong quy trình kho 1 bước, tồn dự báo (`Forecasted`) giảm ngay khi giữ chỗ (`Ready`), còn tồn thực tế (`On Hand`) giảm ngay khi bấm `Produce All`.

---

## 2. Hướng dẫn cho Nhân viên Kế hoạch: Kiểm tra Lệnh sản xuất (MO)

### 2.1 Xem lệnh tự sinh từ đơn bán & kiểm tra đủ/thiếu NVL
1. Vào menu **Manufacturing → Operations → Manufacturing Orders**.
2. Mở MO có cột `Source` trùng mã đơn bán (ví dụ `S00001`). Với `BLV-120`, luôn kiểm tra cả **MO con** (`BTP-MB120`) và **MO cha** (`BLV-120`).
3. Kiểm tra cột `To Consume` (hệ thống tự nhân `SL MO × Định mức BOM`) và bấm **Check availability**:
   - **Available / Ready (xanh):** đủ NVL, sẵn sàng giao xưởng sản xuất.
   - **Not Available / Waiting (đỏ):** thiếu NVL → báo Mua hàng ưu tiên đơn mua sắp về.

![Đơn bán tự sinh MO 2 cấp](../08_Odoo_Config/screenshots/D7/05_so_auto_mo_2cap.png)

### 2.2 Theo dõi lệnh trễ hạn mỗi sáng
- Tại danh sách **Manufacturing Orders**, gõ/chọn bộ lọc **Late** trên thanh tìm kiếm để xem toàn bộ MO đã quá `Scheduled Date` mà chưa hoàn tất.

![Bộ lọc lệnh sản xuất trễ hạn](../10_UAT/screenshots/03_uat_tc09_mo_late.png)

### 2.3 SOP BẮT BUỘC: Xử lý khi khách giảm số lượng hoặc hủy đơn bán (R06)
Do Odoo giữ nguyên MO cũ khi giảm SL hoặc hủy đơn bán, Kế hoạch thực hiện đúng **4 bước** sau mỗi sáng:
1. Nhận thông báo mã đơn bán từ Kinh doanh; đồng thời mở **Manufacturing Orders**, rà cột **`Next Activity`** có cảnh báo đỏ (**`Overdue` / `Exception`**) và kiểm tra thêm danh sách đơn bán chuyển **`Cancelled`** trong ngày.
2. **Luôn lọc danh sách MO theo `Source = mã đơn bán`** (tránh sót MO thứ 2 nếu đơn đó từng tăng số lượng).
3. Với MO chưa bắt đầu sản xuất (`Confirmed`): sửa giảm `Quantity` hoặc bấm **Cancel**. Với MO đang chạy (`In Progress`): báo Quản đốc quyết định hoàn tất phần dở dang hay hủy (`Scrap`).
4. Ghi rõ lý do và người duyệt vào **Log note** trên Chatter, sau đó bấm **`Mark Done`** ở dòng `Exception` trong mục *Planned Activities* để tắt cảnh báo.

![SOP xử lý cảnh báo Exception khi giảm/hủy đơn](../10_UAT/screenshots/01_uat_tc03_sop_r06.png)

---

## 3. Hướng dẫn cho Thủ kho: Nhận hàng, Xuất NVL & Giao thành phẩm

### 3.1 Kiểm tra tồn kho thực tế và tồn dự báo
- Vào **Inventory → Reporting → Stock** (lọc theo nhóm *Nguyên vật liệu* hoặc *Thành phẩm*) để xem ngay `On Hand` (tồn thực tế), `Free to Use` (khả dụng) và `Incoming/Outgoing` (hàng sắp nhập/xuất).

![Đối chiếu tồn kho thực tế theo nhóm sản phẩm](../08_Odoo_Config/screenshots/D7/04_reconciliation_stock.png)

### 3.2 Nhập kho NVL theo đơn mua (Receipt)
1. Khi Mua hàng đã xác nhận RFQ tự sinh thành **Purchase Order (PO)**, phiếu nhập kho tự động xuất hiện tại **Inventory → Operations → Receipts**.
2. Khi xe hàng đến, Thủ kho mở phiếu tương ứng, đếm thực tế và nhập số lượng vào cột **`Quantity`**.
3. Bấm **Validate** → tồn kho tăng ngay lập tức *(nếu giao thiếu, chọn **Create Backorder** để chờ đợt giao bù)*.

![RFQ tự sinh có sẵn đơn giá nhà cung cấp](../08_Odoo_Config/screenshots/D7/06_auto_rfq_with_price.png)

### 3.3 Xuất NVL theo MO & Xử lý cảnh báo vượt định mức
1. Mở MO ở trạng thái `Ready`, cấp phát NVL cho Tổ trưởng theo đúng cột `To Consume`.
2. Nếu thực tế xưởng cần xin thêm NVL vượt định mức BOM (ví dụ do cắt lỗi), Thủ kho sửa số thực dùng ở cột `Quantity` trên tab `Components`:
   - Hệ thống bật hộp thoại **Consumption Warning** (chế độ `Allowed with warning`): Thủ kho bắt buộc ghi rõ lý do vào Chatter trước khi bấm xác nhận tiếp.
   - Với BOM đặt chế độ **Blocked** (NVL giá trị cao): hệ thống **chặn cứng**, phải báo Quản đốc xem xét.

![Chặn tiêu hao vượt định mức ở chế độ Blocked](../10_UAT/screenshots/02_uat_tc06_blocked.png)

### 3.4 Hoàn tất MO (Nhập thành phẩm) & Xuất kho giao hàng (Delivery)
1. Với `BLV-120`, luôn bấm **Produce All** cho **MO con (`BTP-MB120`) trước**, sau đó mới bấm **Produce All** cho **MO cha (`BLV-120`)** khi các công đoạn đã xong và đạt kiểm tra QC.
2. Tồn thành phẩm tăng ngay tại `WH/Stock`, đồng thời tồn NVL tự động trừ khớp thực dùng.
3. Vào **Inventory → Operations → Deliveries**, mở phiếu `WH/OUT/...` tương ứng mã đơn bán → kiểm tra số lượng thực giao → bấm **Validate** (đã tắt thông báo SMS mặc định). Phiếu giao chuyển **Done**, làm căn cứ cho Kế toán đối chiếu xuất hóa đơn trên MISA.

![Hoàn tất sản xuất và tự động trừ tồn NVL](../08_Odoo_Config/screenshots/D7/07_mo_done_stock_moves.png)

---

## 4. Xử lý sự cố thường gặp (FAQ nhanh)

| Tình huống | Nguyên nhân | Cách xử lý |
|---|---|---|
| MO báo `Not Available` dù hàng vừa về | Thủ kho chưa bấm `Validate` phiếu Receipt, hoặc chưa bấm `Check availability` trên MO | Validate phiếu Receipt → quay lại MO bấm `Check availability` |
| Không tạo được MO con cho `BTP-MB120` | Thiếu route `MTO` hoặc `Manufacture` trên sản phẩm | Liên hệ Quản đốc kiểm tra tab Inventory của sản phẩm |
| Không sửa được định mức BOM | Tài khoản chỉ có quyền `Manufacturing / User` (URD-06 AC3) | Gửi yêu cầu cho Quản đốc (`quandoc@minhphat.vn`) phê duyệt & cập nhật |

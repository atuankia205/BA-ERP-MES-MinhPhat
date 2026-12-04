# TÀI LIỆU ĐẶC TẢ CHỨC NĂNG (FRD) – PHẦN 2: MODULE MES, PHÂN QUYỀN VÀ CHUYỂN DỮ LIỆU
### Dự án MP-ERP-01 – Công ty CP Nội thất Minh Phát (giả định)

| Thông tin | Nội dung |
|---|---|
| Phiên bản | 1.1 (đã rà soát kỹ thuật cho D8) |
| Ngày | 01/12/2026 |
| Người soạn | Nguyễn Anh Tuấn – BA |
| Người phê duyệt (giả định) | Bà Nguyễn Thị Lan – Quản đốc xưởng |
| Phạm vi tài liệu | 6 nhóm chức năng bổ sung và triển khai (FN-10 đến FN-15): module tự phát triển `mes_production_log` (2 model, báo cáo đối chiếu, phân quyền), chuyển đổi dữ liệu gốc từ Excel và quy trình sao lưu |
| Tài liệu liên quan | URD v1.2 (đã chốt OQ-01 đến OQ-06), FRD phần 1 (FN-01 đến FN-09), Fit-Gap, To-Be (BR05–BR10) |

> [!NOTE]
> Tài liệu viết theo chuẩn kỹ thuật **Odoo 18 Community** (sử dụng thẻ `<list>` thay cho `<tree>`, `mail.thread` cho Chatter, `ir.config_parameter` cho tham số động) để làm đầu vào trực tiếp cho bước lập trình module ở **D8** và kiểm thử UAT ở **D9**.

---

## 1. Tổng quan kiến trúc module `mes_production_log`

### 1.1 Bảng chức năng và truy vết (hoàn thiện 30/30 URD)

| Mã | Chức năng | URD | Fit-Gap | Loại | Actor chính |
|---|---|---|---|---|---|
| FN-10 | Nhật ký sản xuất theo ca (`mes.production.log`) | URD-15, 16, 17, 18, 19 | R14, R16, R21 | Gap | Tổ trưởng, Quản đốc |
| FN-11 | Phiếu kiểm lỗi QC (`mes.qc.inspection`) và đồng bộ Scrap | URD-20, 21, 22 | R15, R17 | Gap + Config | QC, Quản đốc |
| FN-12 | Báo cáo sản lượng, tỷ lệ lỗi chính thức và đối chiếu Tổ trưởng – QC | URD-23, 24, 25 | R19, R20 | Gap | Quản đốc, Giám đốc |
| FN-13 | Phân quyền và kiểm soát truy cập theo vai trò | URD-27 (và URD-06 AC3) | R18 | Config + Gap | Quản trị, Quản đốc |
| FN-14 | Quy trình chuyển đổi dữ liệu gốc từ Excel | URD-28 | R22 | Fit | BA, Kế hoạch, Thủ kho |
| FN-15 | Sao lưu và khôi phục dữ liệu (Docker / PostgreSQL) | URD-29 | R23 | Config | IT nội bộ |

### 1.2 Thông tin kỹ thuật module (`__manifest__.py`)

| Thuộc tính | Giá trị |
|---|---|
| Tên kỹ thuật | `mes_production_log` |
| Tên hiển thị (`name`) | Quản lý Sản xuất Xưởng (MES) – Minh Phát |
| Phụ thuộc (`depends`) | `['base', 'mail', 'mrp', 'stock']` |
| Tham số cấu hình (`ir.config_parameter`) | `mes_production_log.max_over_ratio` (mặc định `1.5`, tức 150% – OQ-01); `mes_production_log.diff_alert_threshold` (mặc định `5.0`, tức 5% – OQ-02) |
| Thư mục code (D8) | `odoo18\addons\mes_production_log` |

### 1.3 Sơ đồ thực thể – quan hệ (ERD)

```mermaid
erDiagram
    MRP_PRODUCTION ||--o{ MES_PRODUCTION_LOG : "có nhiều nhật ký"
    MRP_WORKCENTER ||--o{ MES_PRODUCTION_LOG : "thuộc công đoạn"
    RES_USERS ||--o{ MES_PRODUCTION_LOG : "tổ trưởng nhập"

    MRP_PRODUCTION ||--o{ MES_QC_INSPECTION : "có nhiều phiếu kiểm"
    MRP_WORKCENTER ||--o{ MES_QC_INSPECTION : "công đoạn gây lỗi / QC"
    RES_USERS ||--o{ MES_QC_INSPECTION : "nhân viên QC nhập"
    STOCK_SCRAP |o--o| MES_QC_INSPECTION : "liên kết hủy hàng"

    MES_PRODUCTION_LOG ||..o{ MES_DEFECT_COMPARISON : "tổng hợp SQL View"
    MES_QC_INSPECTION ||..o{ MES_DEFECT_COMPARISON : "tổng hợp SQL View"
```

### 1.4 Cấu trúc Menu

```text
Sản xuất Xưởng (MES)                [menu_mes_root, icon riêng]
├── Nhật ký sản xuất                [action_mes_production_log]
├── Phiếu kiểm lỗi QC               [action_mes_qc_inspection]
└── Báo cáo                         [menu_mes_reporting]
    ├── Sản lượng theo ca & công đoạn    [action_mes_output_report]
    ├── Tỷ lệ lỗi chính thức (QC)        [action_mes_defect_report]
    └── Đối chiếu lỗi Tổ trưởng – QC     [action_mes_defect_comparison]
```

---

## FN-10. Nhật ký sản xuất theo ca (`mes.production.log`)

| Mục | Nội dung |
|---|---|
| **Truy vết** | URD-15, URD-16, URD-17, URD-18, URD-19 · R14, R16, R21 · BR05, BR07, BR08 · OQ-01, OQ-03, OQ-04 |
| **Actor** | Tổ trưởng (tạo, sửa nháp, xác nhận), Quản đốc (xem, mở lại phiếu đã xác nhận), Kế hoạch / Giám đốc / QC (chỉ xem) |
| **Menu** | Sản xuất Xưởng (MES) → Nhật ký sản xuất |
| **Kế thừa** | `_inherit = ['mail.thread']` (ghi lịch sử thay đổi trạng thái và lý do mở lại theo NFR-03 và OQ-03) |
| **Điều kiện trước** | Có ít nhất 1 MO ở trạng thái `Confirmed`, `In Progress` hoặc `To Close`; đã khai báo 4 Work Center |
| **Kết quả** | Bản ghi sản lượng đạt, lỗi sơ bộ và dừng máy theo ca, công đoạn; trạng thái `Nháp` → `Đã xác nhận` |

### 10.1 Vòng đời trạng thái

```mermaid
stateDiagram-v2
    [*] --> draft: Tổ trưởng tạo mới
    draft --> confirmed: Bấm "Xác nhận" (Tổ trưởng / Quản đốc)
    confirmed --> draft: Bấm "Mở lại" (chỉ Quản đốc, bắt buộc ghi lý do vào Chatter)
```

### 10.2 Bảng trường dữ liệu (`mes.production.log`)

| Tên kỹ thuật | Nhãn hiển thị | Kiểu dữ liệu | Bắt buộc | Mặc định / Công thức | Ràng buộc và ghi chú |
|---|---|---|---|---|---|
| `name` | Mã nhật ký | `Char` | Có | Tự sinh `LOG/YYYY/0001` (`ir.sequence`) | Readonly, duy nhất (`_sql_constraints`) |
| `date` | Ngày sản xuất | `Date` | Có | `fields.Date.context_today` | Không lớn hơn ngày hiện tại (`date <= today`) |
| `shift` | Ca làm việc | `Selection` | Có | Bắt buộc quy đổi giờ UTC của server sang múi giờ Việt Nam (`Asia/Ho_Chi_Minh` qua `fields.Datetime.context_timestamp`) trước khi xét: `< 14h` → `ca1`, `>= 14h` → `ca2` | `('ca1', 'Ca 1 (06:00–14:00)')`, `('ca2', 'Ca 2 (14:00–22:00)')` |
| `production_id` | Lệnh sản xuất (MO) | `Many2one('mrp.production')` | Có | — | Domain: `[('state', 'in', ('confirmed', 'progress', 'to_close'))]` |
| `product_id` | Sản phẩm | `Many2one('product.product')` | — | `related='production_id.product_id'`, `store=True` | Readonly |
| `mo_qty` | SL kế hoạch MO | `Float` | — | `related='production_id.product_qty'` | Readonly |
| `workcenter_id` | Công đoạn (Work Center) | `Many2one('mrp.workcenter')` | Có | — | Domain: `[('code', '!=', 'WC-QC')]` (loại trừ `QC cuối chuyền` để Tổ trưởng không chọn nhầm) |
| `leader_id` | Tổ trưởng ghi nhận | `Many2one('res.users')` | Có | `lambda self: self.env.user` | `tracking=True`, readonly với Tổ trưởng |
| `qty_good` | SL đạt | `Integer` | Có | `0` | `>= 0` |
| `qty_defect_prelim` | SL lỗi sơ bộ | `Integer` | Có | `0` | `>= 0`. Chỉ dùng để đối chiếu, **không** tính tỷ lệ lỗi chính thức (BR10) |
| `qty_logged_before` | Đã ghi trước đó | `Integer` (compute) | — | Tổng `(qty_good + qty_defect_prelim)` của **cả bản ghi `draft` và `confirmed`** cùng `production_id` và `workcenter_id` | Cộng cả `draft` để chống tách nhiều phiếu nháp lách ngưỡng 150%; loại trừ `self._origin.id` khi đang sửa trên form để tránh lỗi `NewId` trong `@api.depends` |
| `qty_total_cumulative` | Lũy kế sau phiếu này | `Integer` (compute) | — | `qty_logged_before + qty_good + qty_defect_prelim` | — |
| `cumulative_display` | Tiến độ ghi nhận | `Char` (compute) | — | Chuỗi `"Đã ghi {qty_logged_before} / {int(mo_qty)}"` | Hiển thị nổi bật ngay đầu form (URD-16 AC1) |
| `is_over_mo` | Vượt SL kế hoạch MO | `Boolean` (compute) | — | `qty_total_cumulative > mo_qty` (khi `mo_qty > 0`) | Kích hoạt cảnh báo mềm và bắt buộc `over_mo_reason` |
| `over_mo_reason` | Lý do vượt SL MO | `Text` | Khi `is_over_mo` = True | — | Ví dụ: *"Làm bù 3 chiếc hỏng sơn"* (BR07) |
| `downtime_min` | Thời gian dừng máy (phút) | `Integer` | Không | `0` | `>= 0` |
| `downtime_reason` | Lý do dừng máy | `Selection` | Khi `downtime_min > 0` | — | 5 giá trị (OQ-04): `thieu_vt` (Thiếu vật tư), `may_hong` (Máy hỏng), `cho_son` (Chờ sơn khô), `mat_dien` (Mất điện), `khac` (Khác) |
| `downtime_note` | Ghi chú dừng máy | `Text` | Khi `downtime_reason == 'khac'` | — | Bắt buộc mô tả cụ thể khi chọn Khác (OQ-04) |
| `state` | Trạng thái | `Selection` | Có | `'draft'` | `('draft', 'Nháp')`, `('confirmed', 'Đã xác nhận')`, `tracking=True` |
| `note` | Ghi chú chung | `Text` | Không | — | Tùy chọn |

### 10.3 Luồng chính và tương tác màn hình
1. Tổ trưởng mở menu **Nhật ký sản xuất**, bấm **Mới (New)**. Hệ thống tự điền `Ngày sản xuất`, `Ca làm việc`, `Tổ trưởng ghi nhận` (URD-19 AC1).
2. Tổ trưởng chọn `Lệnh sản xuất (MO)` và `Công đoạn`. Hệ thống tự động hiển thị sản phẩm, SL kế hoạch và dòng `Tiến độ ghi nhận` (ví dụ: *"Đã ghi 90 / 100"*).
3. Tổ trưởng nhập `SL đạt`, `SL lỗi sơ bộ` (nếu có) và `Thời gian dừng máy` + `Lý do dừng máy` (nếu có sự cố).
4. Nếu tổng lũy kế vượt `SL kế hoạch MO` (`is_over_mo = True`), màn hình hiện dải cảnh báo màu vàng (banner alert) ngay trên form và yêu cầu điền `Lý do vượt SL MO`.
5. Tổ trưởng bấm **Lưu** (trạng thái `Nháp`), có thể sửa hoặc tạo thêm nhiều dòng nhật ký khác trong cùng ca/công đoạn/MO (BR05).
6. Cuối ca, Tổ trưởng rà soát và bấm **Xác nhận (Confirm)** → phiếu chuyển `Đã xác nhận`, toàn bộ trường chuyển readonly và dữ liệu được đưa vào báo cáo sản lượng.

### 10.4 Luồng thay thế và ngoại lệ
- **A1 – Vượt ngưỡng chặn cứng (OQ-01):** Khi `qty_total_cumulative > mo_qty * max_over_ratio` (mặc định `1.5`, lấy từ `ir.config_parameter`), hệ thống ném `ValidationError`: *"Tổng lũy kế (X) vượt quá 150% SL kế hoạch MO (Y). Vui lòng kiểm tra lại số liệu nhập."*
- **A2 – Phiếu rỗng:** Khi `qty_good == 0`, `qty_defect_prelim == 0` và `downtime_min == 0`, hệ thống báo lỗi không cho lưu.
- **A3 – Quản đốc mở lại phiếu đã xác nhận (OQ-03):** Quản đốc bấm nút **Mở lại (Reopen)** → hiện hộp thoại (wizard `mes.log.reopen.wizard`) yêu cầu nhập `Lý do mở lại` (bắt buộc). Sau khi xác nhận, hệ thống ghi log vào Chatter (`"Quản đốc mở lại phiếu. Lý do: ..."`), chuyển `state = 'draft'`. Nút này ẩn với Tổ trưởng, Kế hoạch, QC, Giám đốc.
- **A4 – Xóa bản ghi:** Chỉ cho phép xóa khi `state == 'draft'`; chặn xóa phiếu `confirmed` (kể cả qua `unlink()`).

### 10.5 Thiết kế giao diện (Views)
- **Form View (tối ưu điện thoại / máy tính bảng – URD-19):** 2 nhóm gọn đặt trên cùng 1 màn hình cuộn ngắn; thanh `header` có nút `Xác nhận`, `Mở lại` và `statusbar`; banner cảnh báo `invisible="not is_over_mo"`; các trường `over_mo_reason`, `downtime_reason`, `downtime_note` ẩn động khi không cần thiết để Tổ trưởng nhập dưới 1 phút.
- **List View:** `name`, `date`, `shift`, `production_id`, `product_id`, `workcenter_id`, `leader_id`, `qty_good`, `qty_defect_prelim`, `downtime_min`, `state` (badge màu: Nháp = xám, Đã xác nhận = xanh lá). Có dòng tổng (`sum="Tổng"`).
- **Search View:** tìm theo `name`, `production_id`, `product_id`, `leader_id`; Filter: *Hôm nay*, *Ca 1*, *Ca 2*, *Đã xác nhận*, *Có dừng máy*, *Vượt SL MO*; Group By: *Ngày*, *Ca*, *Công đoạn*, *Lệnh sản xuất*, *Tổ trưởng*.

**Kiểm thử gợi ý:** URD-15 AC1–3; URD-16 AC1–3; URD-17 AC1–2; URD-18 AC1–2; URD-19 AC1–2.

---

## FN-11. Phiếu kiểm lỗi QC (`mes.qc.inspection`) và đồng bộ Scrap

| Mục | Nội dung |
|---|---|
| **Truy vết** | URD-20, URD-21, URD-22 · R15, R17 · BR06, BR08, BR10 · OQ-05 |
| **Actor** | Nhân viên QC (tạo, sửa nháp, xác nhận, tạo phiếu Scrap), Quản đốc (xem, mở lại), Giám đốc / Tổ trưởng (chỉ xem) |
| **Menu** | Sản xuất Xưởng (MES) → Phiếu kiểm lỗi QC |
| **Kế thừa** | `_inherit = ['mail.thread']` |
| **Điều kiện trước** | Có MO đã xác nhận hoặc đang sản xuất; Work Center `"QC cuối chuyền"` đã được tạo trong dữ liệu gốc |
| **Kết quả** | Bản ghi chất lượng chính thức (nguồn duy nhất cho tỷ lệ lỗi – BR10) và phiếu `stock.scrap` liên kết nếu hướng xử lý là Hủy |

### 11.1 Bảng trường dữ liệu (`mes.qc.inspection`)

| Tên kỹ thuật | Nhãn hiển thị | Kiểu dữ liệu | Bắt buộc | Mặc định / Công thức | Ràng buộc và ghi chú |
|---|---|---|---|---|---|
| `name` | Mã phiếu QC | `Char` | Có | Tự sinh `QC/YYYY/0001` (`ir.sequence`) | Readonly, duy nhất |
| `date` | Ngày kiểm tra | `Date` | Có | `fields.Date.context_today` | `date <= today` |
| `shift` | Ca làm việc | `Selection` | Có | Tự chọn theo giờ VN (`ca1` / `ca2`) | Giống `mes.production.log` |
| `production_id` | Lệnh sản xuất (MO) | `Many2one('mrp.production')` | Có | — | Domain: `[('state', 'in', ('confirmed', 'progress', 'to_close', 'done'))]` |
| `product_id` | Sản phẩm | `Many2one('product.product')` | — | `related='production_id.product_id'`, `store=True` | Readonly |
| `workcenter_id` | Công đoạn (nguồn lỗi / QC) | `Many2one('mrp.workcenter')` | Có | Mặc định chọn Work Center mã `WC-QC` (*QC cuối chuyền*) theo OQ-05 | Nếu xác định rõ khâu gây lỗi (Cắt, Lắp ráp, Sơn) thì chọn công đoạn đó |
| `inspector_id` | Nhân viên QC | `Many2one('res.users')` | Có | `lambda self: self.env.user` | `tracking=True`, readonly với QC |
| `qty_checked` | SL kiểm tra | `Integer` | Có | `1` | `> 0` |
| `qty_pass` | SL đạt | `Integer` | Có | `0` | `>= 0` |
| `qty_defect` | SL lỗi chính thức | `Integer` | Có | `0` | `>= 0`. Phải thỏa `qty_pass + qty_defect == qty_checked` (URD-20 AC2) |
| `defect_rate` | Tỷ lệ lỗi (%) | `Float` (compute, `store=True`) | — | `(qty_defect / qty_checked) * 100` nếu `qty_checked > 0` ngược lại `0.0` | Định dạng 2 chữ số thập phân |
| `defect_reason` | Lý do lỗi | `Selection` | Khi `qty_defect > 0` | — | 5 mục chuẩn (BR06): `nut_go` (Nứt gỗ), `sai_kt` (Sai kích thước), `loi_son` (Lỗi sơn), `thieu_pk` (Thiếu phụ kiện), `khac` (Khác) |
| `disposition` | Hướng xử lý | `Selection` | Khi `qty_defect > 0` | `'none'` | `none` (Không có lỗi), `rework` (Làm lại), `scrap` (Hủy - Scrap). Khi `qty_defect > 0`, chỉ chấp nhận `rework` hoặc `scrap` |
| `scrap_id` | Phiếu hủy kho (Scrap) | `Many2one('stock.scrap')` | Không | — | Readonly, gán tự động khi bấm nút *Tạo phiếu hủy* |
| `scrap_state` | Trạng thái phiếu hủy | `Selection` | — | `related='scrap_id.state'`, `store=False` | Readonly; hiển thị rõ phiếu Scrap đang Nháp (`draft`) hay Hoàn tất (`done`), dùng chặn mở lại ở A4 |
| `state` | Trạng thái | `Selection` | Có | `'draft'` | `draft` (Nháp), `confirmed` (Đã xác nhận), `tracking=True` |
| `note` | Ghi chú / Mô tả lỗi | `Text` | Khi `defect_reason == 'khac'` | — | Khuyến nghị ghi rõ vị trí lỗi |

### 11.2 Luồng chính và đồng bộ Scrap (URD-22)
1. Nhân viên QC mở **Phiếu kiểm lỗi QC**, bấm **Mới**. Hệ thống tự điền `Ngày`, `Ca`, `Nhân viên QC` và mặc định `Công đoạn` là **QC cuối chuyền** (OQ-05).
2. QC chọn `Lệnh sản xuất (MO)`. Nếu xác định rõ sản phẩm lỗi phát sinh từ công đoạn nào (ví dụ *Sơn – Hoàn thiện*), QC đổi `Công đoạn` tương ứng để số liệu vào đúng khâu trên báo cáo tỷ lệ lỗi.
3. QC nhập `SL kiểm tra` và `SL lỗi chính thức`. Để tối ưu nhập nhanh (NFR-01), áp dụng quy tắc `@api.onchange`:
   - Khi thay đổi `qty_checked` hoặc `qty_defect`: tự động tính `qty_pass = max(0, qty_checked - qty_defect)`.
   - Khi `qty_defect == 0`: tự động đặt lại `disposition = 'none'` và `defect_reason = False`.
   - Hệ thống tự tính `Tỷ lệ lỗi (%)` và kiểm tra ràng buộc `SL đạt + SL lỗi == SL kiểm tra` khi lưu.
4. Nếu `SL lỗi > 0`, QC chọn `Lý do lỗi` và `Hướng xử lý` (`Làm lại` hoặc `Hủy`).
5. QC bấm **Xác nhận** → phiếu chuyển `Đã xác nhận`, khóa sửa.
6. **Nếu `Hướng xử lý == 'Hủy (Scrap)'` và chưa có `scrap_id`:** nút **Tạo phiếu hủy (Scrap)** hiện trên thanh `header`. Khi bấm, hệ thống tạo bản ghi `stock.scrap` điền sẵn:
   - `product_id = self.product_id.id`
   - `scrap_qty = self.qty_defect`
   - `production_id = self.production_id.id`
   - `origin = self.name`
   - Mở form `stock.scrap` đã điền sẵn để người dùng kiểm tra tồn kho trước khi bấm Validate, đồng thời gắn `scrap_id` ngược về phiếu QC.

> [!NOTE]
> **Lưu ý kỹ thuật về thời điểm tạo Scrap (kiểm chứng ở D7–D8):** khi MO chưa chuyển `Done`, thành phẩm chưa được nhập vào `WH/Stock`, nên lúc bấm Validate trên `stock.scrap` có thể bị Odoo cảnh báo thiếu tồn khả dụng. Cần kiểm tra kỹ `location_id` và thời điểm tạo/xác nhận phiếu Scrap (trước hay sau khi Produce MO) trong bước cấu hình D7–D8.

### 11.3 Luồng thay thế
- **A1 – Lô kiểm không có lỗi (`qty_defect == 0`):** `@api.onchange` tự xóa `defect_reason` (`False`) và đặt `disposition = 'none'`; không bắt buộc nhập lý do lỗi; không hiện nút tạo Scrap.
- **A2 – Tổng không khớp:** `qty_pass + qty_defect != qty_checked` → báo `ValidationError`: *"SL đạt + SL lỗi phải bằng SL kiểm tra."*
- **A3 – Bỏ trống lý do khi có lỗi:** `qty_defect > 0` mà `defect_reason` trống → báo `ValidationError`: *"Vui lòng chọn Lý do lỗi khi SL lỗi lớn hơn 0."* (URD-21 AC1).
- **A4 – Quản đốc mở lại phiếu QC đã xác nhận:** tương tự FN-10; chỉ cho phép mở lại khi `scrap_state != 'done'` (nếu `scrap_state == 'done'`, tức phiếu hủy kho đã hoàn tất, hệ thống chặn mở lại để tránh lệch tồn kho).

### 11.4 Thiết kế giao diện (Views)
- **Form View:** bố cục gọn 2 cột, hiển thị nổi bật `defect_rate` (dạng phần trăm); ẩn `defect_reason` và `disposition` khi `qty_defect == 0`; có Smart Button hoặc link mở thẳng `scrap_id`.
- **List View:** `name`, `date`, `shift`, `production_id`, `product_id`, `workcenter_id`, `qty_checked`, `qty_pass`, `qty_defect`, `defect_rate` (bôi đỏ `decoration-danger` khi `> 5`), `defect_reason`, `disposition`, `state`.
- **Search View:** tìm theo `name`, `production_id`, `product_id`; Filter: *Tỷ lệ lỗi > 5%*, *Hướng xử lý: Hủy*, *Hướng xử lý: Làm lại*, *Đã xác nhận*; Group By: *Công đoạn*, *Lý do lỗi*, *Ca*, *Tuần (`date:week`)*, *Sản phẩm*.

**Kiểm thử gợi ý:** URD-20 AC1, AC1b, AC2; URD-21 AC1–2; URD-22 AC1.

---

## FN-12. Báo cáo sản lượng, tỷ lệ lỗi chính thức và đối chiếu Tổ trưởng – QC

| Mục | Nội dung |
|---|---|
| **Truy vết** | URD-23, URD-24, URD-25 · R19, R20 · BR10 · OQ-02 |
| **Actor** | Quản đốc, Giám đốc, QC (chỉ xem) |
| **Menu** | Sản xuất Xưởng (MES) → Báo cáo |
| **Điều kiện trước** | Có các bản ghi `mes.production.log` và `mes.qc.inspection` ở trạng thái `Đã xác nhận` |
| **Kết quả** | 3 màn hình báo cáo thời gian thực ngay khi kết thúc ca |

### 12.1 Báo cáo sản lượng theo ngày, ca, công đoạn (URD-25)
- **Nguồn dữ liệu:** `mes.production.log`, domain mặc định `[('state', '=', 'confirmed')]`.
- **View:** `pivot`, `graph` (biểu đồ cột), `list`.
- **Chỉ số (Measures):** `qty_good` (Tổng SL đạt), `downtime_min` (Tổng phút dừng máy).
- **Chiều phân tích mặc định:** Hàng = `workcenter_id` (Công đoạn), Cột = `date:day` / `shift` (Ngày / Ca). Có thể xoay theo `product_id` hoặc `leader_id`.

### 12.2 Báo cáo tỷ lệ lỗi chính thức (URD-24, BR10)
- **Nguồn dữ liệu:** `mes.qc.inspection`, domain mặc định `[('state', '=', 'confirmed')]`. **Tuyệt đối không cộng dồn** `qty_defect_prelim` từ `mes.production.log`.
- **View:** `pivot`, `graph` (biểu đồ cột / tròn theo lý do lỗi), `list`.
- **Chỉ số (Measures):** trên Pivot chỉ tổng hợp `SUM` cho `qty_checked` và `qty_defect` (**không dùng** `aggregator="avg"` cho `defect_rate` vì trung bình cộng làm sai tỷ lệ lỗi có trọng số giữa các lô kích thước khác nhau). Tỷ lệ lỗi tổng hợp đọc theo công thức có trọng số `SUM(qty_defect) / SUM(qty_checked)` (hoặc tính qua SQL View riêng nếu cần hiển thị cột tỷ lệ tổng hợp). Trường `defect_rate` dùng trên List View ở mức từng phiếu và làm điều kiện lọc.
- **Chiều phân tích mặc định:** Hàng = `workcenter_id` (Công đoạn) và `defect_reason` (Lý do lỗi); Cột = `date:week` (Tuần) hoặc `shift` (Ca).
- **Bộ lọc nhanh:** *"Tỷ lệ lỗi > 5%"* (`domain="[('defect_rate', '>', 5.0)]"`) – URD-24 AC3.

### 12.3 Báo cáo đối chiếu lỗi Tổ trưởng – QC (`mes.defect.comparison`, URD-23, OQ-02)
- **Kỹ thuật triển khai:** Model đọc-chỉ dùng PostgreSQL View (`_auto = False`) tổng hợp từ 2 bảng đã xác nhận (`state = 'confirmed'`), giữ nguyên khóa nhóm `(production_id, date, shift)`.
- **Cấu trúc SQL chống nhân bản dòng (bắt buộc cho D8):** do BR05 cho phép nhiều dòng nhật ký và nhiều phiếu QC trong cùng `(MO, Ngày, Ca)`, nếu `JOIN` trực tiếp 2 bảng sẽ sinh tích Đề-các làm nhân đôi `SUM`. Câu lệnh tạo View bắt buộc viết theo 2 bước:
  1. Tạo **2 CTE (hoặc subquery) độc lập** thực hiện `GROUP BY production_id, date, shift` riêng trên `mes_production_log` (`state = 'confirmed'`) và `mes_qc_inspection` (`state = 'confirmed'`).
  2. Thực hiện **`FULL OUTER JOIN`** giữa 2 CTE theo `(production_id, date, shift)` và sinh khóa chính bằng `ROW_NUMBER() OVER (ORDER BY COALESCE(l.production_id, q.production_id), COALESCE(l.date, q.date), COALESCE(l.shift, q.shift)) AS id`.
  > [!TIP]
  > **Vì sao nhóm theo `(MO, Ngày, Ca)` thay vì ép khớp `workcenter_id`?** Theo OQ-05, Tổ trưởng ghi nhật ký tại các công đoạn *Cắt / Lắp ráp / Sơn*, trong khi QC thường kiểm tại *QC cuối chuyền*. Nếu ghép theo `workcenter_id`, hai bên sẽ bị tách dòng và không đối chiếu được. Nhóm theo `(MO, Ngày, Ca)` cho phép so trực tiếp tổng lỗi sơ bộ Tổ trưởng ghi với tổng lỗi chính thức QC phát hiện trên cùng lệnh và ca đó.

| Tên kỹ thuật | Nhãn hiển thị | Kiểu | Công thức SQL / Compute |
|---|---|---|---|
| `production_id` | Lệnh sản xuất | `Many2one('mrp.production')` | Khóa nhóm (`COALESCE(l.production_id, q.production_id)`) |
| `product_id` | Sản phẩm | `Many2one('product.product')` | Từ `mrp_production` |
| `date` | Ngày | `Date` | Khóa nhóm (`COALESCE(l.date, q.date)`) |
| `shift` | Ca | `Selection` | Khóa nhóm (`COALESCE(l.shift, q.shift)`) |
| `qty_defect_leader` | Lỗi sơ bộ (Tổ trưởng) | `Integer` | `COALESCE(l.qty_defect_leader, 0)` (đã `SUM` trong CTE nhật ký) |
| `qty_checked_qc` | SL kiểm (QC) | `Integer` | `COALESCE(q.qty_checked_qc, 0)` (đã `SUM` trong CTE QC) |
| `qty_defect_qc` | Lỗi chính thức (QC) | `Integer` | `COALESCE(q.qty_defect_qc, 0)` (đã `SUM` trong CTE QC) |
| `diff_qty` | Chênh lệch (SL) | `Integer` | `ABS(qty_defect_leader - qty_defect_qc)` |
| `diff_rate` | Tỷ lệ chênh lệch (%) | `Float` | `CASE WHEN qty_checked_qc > 0 THEN (ABS(qty_defect_leader - qty_defect_qc)::float / qty_checked_qc) * 100.0 ELSE 0.0 END` (OQ-02: tránh chia cho 0) |
| `is_alert` | Cảnh báo lệch | `Boolean` | Đọc ngưỡng động từ `ir_config_parameter` (`key = 'mes_production_log.diff_alert_threshold'`, dự phòng `COALESCE(..., 5.0)`): `qty_checked_qc > 0 AND diff_rate > threshold` (hoặc tính bằng Python `@api.depends` đọc cùng tham số đó, không hard-code `5.0`) |

- **Giao diện List View & Search View:**
  - Dùng `decoration-danger="is_alert == True"` để tô đỏ các dòng vượt ngưỡng cảnh báo (URD-23 AC2).
  - Bộ lọc nhanh: *"Chỉ hiện dòng cảnh báo lệch"*.
  - Bổ sung **`Group By: Lệnh sản xuất (MO)`** trên Search View để Quản đốc đối chiếu được tổng lỗi toàn MO trong trường hợp QC kiểm hàng vắt sang ca sau hoặc ngày hôm sau.
- **Quy ước vận hành & lưu ý nghiệp vụ (đưa vào hướng dẫn D10):**
  - Khi tạo phiếu QC, nhân viên QC nhập đúng **Ngày và Ca sản xuất của lô hàng** thay vì ca kiểm tra nếu lô đó bị kiểm sang ca kế tiếp, nhằm tránh báo lệch giả.
  - Dòng tô đỏ (`is_alert = True`, vượt ngưỡng 5%) chỉ là **cờ cảnh báo để Quản đốc rà soát nguyên nhân** (ví dụ: sản phẩm hỏng đã bị loại ngay ở khâu Cắt/Lắp ráp nên không chuyển tới QC cuối chuyền), **không tự động kết luận sai phạm** của Tổ trưởng hay QC.

**Kiểm thử gợi ý:** URD-23 AC1–2; URD-24 AC1–3; URD-25 AC1–2.

---

## FN-13. Phân quyền và kiểm soát truy cập

| Mục | Nội dung |
|---|---|
| **Truy vết** | URD-27, URD-06 AC3 · R18 · BR08 · OQ-03 |
| **Actor** | Quản trị hệ thống (IT / BA cấu hình) |
| **File cấu hình** | `security/mes_security.xml` (Groups & Record Rules), `security/ir.model.access.csv` |

### 13.1 Danh sách nhóm quyền mới (Module `mes_production_log`)

| Mã nhóm (`id`) | Tên hiển thị | Kế thừa | Áp dụng cho nhân sự |
|---|---|---|---|
| `group_mes_viewer` | MES: Xem báo cáo | `base.group_user` | Giám đốc (SH01), Kế hoạch (SH03) |
| `group_mes_leader` | MES: Tổ trưởng | `group_mes_viewer` | 3 Tổ trưởng (SH05) |
| `group_mes_qc` | MES: Nhân viên QC | `group_mes_viewer` | Nhân viên QC (SH06) |
| `group_mes_manager` | MES: Quản đốc | `group_mes_leader`, `group_mes_qc` | Quản đốc xưởng (SH02) |

*(Công nhân sản xuất – SH11 – không có tài khoản đăng nhập hệ thống theo BR08).*

### 13.2 Ma trận phân quyền mức Model (`ir.model.access.csv`)

Quy ước: `R` = Đọc, `W` = Sửa, `C` = Tạo, `D` = Xóa.

| Model | `group_mes_viewer` | `group_mes_leader` | `group_mes_qc` | `group_mes_manager` |
|---|---|---|---|---|
| `mes.production.log` | R | R, W, C, D *(theo rule)* | R | R, W, C, D |
| `mes.qc.inspection` | R | R | R, W, C, D *(theo rule)* | R, W, C, D |
| `mes.defect.comparison` | R | R | R | R |
| `mes.log.reopen.wizard` | — | — | — | R, W, C, D |

### 13.3 Luật kiểm soát mức bản ghi (`ir.rule` – Record Rules)

| Đối tượng | Nhóm áp dụng | Quyền áp dụng | Domain | Ý nghĩa |
|---|---|---|---|---|
| `mes.production.log` | `group_mes_leader` | Write, Unlink | `[('leader_id', '=', user.id)]` | Tổ trưởng A chỉ kiểm soát quyền sở hữu phiếu của mình, **không sửa/xóa được** phiếu của Tổ trưởng B (URD-27 AC1) |
| `mes.production.log` | `group_mes_manager` | Read, Write, Create, Unlink | `[(1, '=', 1)]` | Quản đốc xem và quản trị toàn bộ phiếu |
| `mes.qc.inspection` | `group_mes_qc` | Write, Unlink | `[('inspector_id', '=', user.id)]` | QC chỉ sửa/xóa phiếu do mình tạo |
| `mes.qc.inspection` | `group_mes_manager` | Read, Write, Create, Unlink | `[(1, '=', 1)]` | Quản đốc quản trị toàn bộ phiếu QC |

> [!IMPORTANT]
> **Tránh lỗi `AccessError` của Odoo khi xác nhận phiếu:** không đặt điều kiện `('state', '=', 'draft')` trong `ir.rule` quyền `Write`, vì Odoo kiểm tra `ir.rule` cả **trước và sau** khi ghi nên sẽ chặn chính thao tác chuyển `draft → confirmed`. Thay vào đó, `ir.rule` chỉ kiểm soát **quyền sở hữu**, còn quy tắc khóa sửa/xóa bản ghi đã `confirmed` (URD-18 AC1) được kiểm soát trong phương thức `write()` và `unlink()` của model: cho phép chuyển `draft → confirmed` qua `action_confirm()`, chặn mọi sửa/xóa trực tiếp khi `state == 'confirmed'`, và chỉ cho phép `group_mes_manager` mở lại phiếu (`confirmed → draft`) qua wizard kèm ghi Chatter.

### 13.4 Phân quyền phân hệ chuẩn Odoo (URD-06 AC3)
- **Quản đốc (SH02) và Kế hoạch (SH03):** gán quyền `Manufacturing / Administrator` để tạo và sửa BOM, Work Center.
- **Tổ trưởng (SH05), Thủ kho (SH04), Kinh doanh (SH08):** chỉ gán `Manufacturing / User` (không có quyền sửa cấu trúc BOM) và quyền tương ứng ở Inventory / Sales.

**Kiểm thử gợi ý:** URD-27 AC1–2; URD-06 AC3; URD-18 AC2.

---

## FN-14. Quy trình chuyển đổi dữ liệu gốc từ Excel

| Mục | Nội dung |
|---|---|
| **Truy vết** | URD-28 · R22 |
| **Actor** | BA (chủ trì import), Kế hoạch & Thủ kho (cung cấp và đối chiếu dữ liệu) |
| **Tài liệu đi kèm** | `07_Data_Migration\07_Data_Migration_MinhPhat.xlsx` và `07_Data_Migration\07_Ke_hoach_Chuyen_du_lieu.md` |

### Thứ tự import bắt buộc (tránh lỗi tham chiếu khóa ngoại)
0. **Tiền điều kiện DB sạch** (`res.company`, `uom.uom`, `product.category`, `resource.calendar`): đổi tiền tệ công ty sang **VND**; bật cấu hình **C1–C5** (Work Orders, Multi-Step Routes, Unarchive route MTO, Units of Measure, tắt Lot/Serial); tạo sẵn 3 nhóm sản phẩm (*Thành phẩm, Bán thành phẩm, Nguyên vật liệu*), bộ UoM (*Cái, Tấm, Bộ, Mét, Lít, Kg*) và lịch làm việc **2 ca (06:00–22:00)**.
1. **Nhà cung cấp & Khách hàng** (`res.partner` – sheet `01_Partners`): 5 NCC + 3 khách hàng B2B; giữ định dạng Text (`@`) cho `Phone` và `Tax ID (MST)` để không mất số `0` đầu.
2. **Trung tâm sản xuất** (`mrp.workcenter` – sheet `03_Work_Centers`): 4 Work Center (`WC-CAT`, `WC-LAP`, `WC-SON`, `WC-QC`) gắn lịch 2 ca (`WC-QC` dùng mặc định cho phiếu kiểm MES theo OQ-05).
3. **Sản phẩm** (`product.template` – sheet `02_Products`): 12 NVL (route `Buy`, gắn Vendor mặc định, `Vendor Price (VND)` map vào `seller_ids/price`, và Lead time), 1 Bán thành phẩm (`BTP-MB120`, route `MTO + Manufacture`), 3 Thành phẩm (`BLV-120`, `GVP-01`, `THS-02`, route `MTO + Manufacture`).
4. **Định mức BOM 2 cấp** (`mrp.bom` – sheet `04_BOM_2Cap`): tổng **4 BOM (22 dòng NVL, 9 công đoạn – 31 dòng chi tiết)**; khuyến nghị **nhập tay trực tiếp 4 BOM** trên giao diện Odoo (~5 phút, tránh lỗi bảng gộp Component/Operation): tạo BOM cấp 2 `BTP-MB120` trước rồi 3 BOM thành phẩm; thống nhất 3 công đoạn Cắt–Lắp ráp–Sơn cho cả 3 thành phẩm (không gắn `WC-QC` vào BOM); đặt `Flexible Consumption = Allowed with warning` ở cấp BOM.
5. **Quy tắc tồn tối thiểu** (`stock.warehouse.orderpoint` – sheet `05_Reordering_Rules`): 12 quy tắc Min/Max cho 12 NVL (luôn map sản phẩm theo `Internal Reference`).
6. **Tồn đầu kỳ** (`stock.quant` – sheet `06_Opening_Stock`): cập nhật tồn kho đầu kỳ cho 12 NVL tại `WH/Stock` (map theo `Internal Reference`).

### Kiểm tra sau import (URD-28 AC1–2)
- Sử dụng nút **Test** của Odoo Import trước khi bấm **Import** để phát hiện lỗi định dạng từng dòng.
- Đối chiếu số dòng thành công trên hệ thống phải bằng **100%** số dòng hợp lệ trong file Excel nguồn và khớp bảng tổng hợp tại sheet `07_Kiem_tra_Tong_hop` (8 đối tác, 4 Work Center, 16 sản phẩm, 4 BOM / 31 dòng, 12 quy tắc Min/Max, 12 dòng tồn đầu kỳ).

---

## FN-15. Sao lưu và khôi phục dữ liệu (Docker / PostgreSQL)

| Mục | Nội dung |
|---|---|
| **Truy vết** | URD-29 · R23 · NFR-05 |
| **Actor** | IT nội bộ (SH10), BA |
| **Môi trường** | Docker Compose (`odoo-web` Odoo 18 + `odoo-db` PostgreSQL 16) |

### Quy trình vận hành
1. **Sao lưu (Backup) – chạy hằng ngày lúc 22:30 (sau Ca 2):**
   ```powershell
   docker compose exec -T db pg_dump -U odoo -d minhphat_prod > backup_minhphat_YYYYMMDD.sql
   ```
   *(Hoặc xuất cả database + filestore qua `/web/database/manager` → Backup định dạng `.zip`).*
2. **Khôi phục (Restore) – kiểm thử định kỳ và khi có sự cố:**
   ```powershell
   docker compose exec db psql -U odoo -c "CREATE DATABASE minhphat_restore;"
   Get-Content backup_minhphat_YYYYMMDD.sql | docker compose exec -T db psql -U odoo -d minhphat_restore
   ```
3. **Kiểm tra sau khôi phục (URD-29 AC1):** đăng nhập database `minhphat_restore`, kiểm tra đủ sản phẩm, BOM, MO và bản ghi `mes.production.log` khớp 100% bản gốc.

---

## 2. Phương án phân pha khi lập trình D8 (nếu quá tải)

Theo kế hoạch đã chốt ở D4, thứ tự ưu tiên lập trình module `mes_production_log` ở D8:
1. **Bắt buộc (Must – P1):** `mes.production.log` cơ bản + ràng buộc lũy kế/ngưỡng 150% (`URD-15, 16`), `mes.qc.inspection` + bắt buộc lý do lỗi (`URD-20, 21`), Báo cáo sản lượng & tỷ lệ lỗi chính thức (`URD-24, 25`), Phân quyền (`URD-27`).
2. **Ưu tiên 2 (Should – P2):** Dừng máy 5 lý do (`URD-17`), Chốt cuối ca + wizard mở lại của Quản đốc (`URD-18`), Đồng bộ nút tạo Scrap (`URD-22`), SQL View đối chiếu Tổ trưởng – QC (`URD-23`).

*(Với kiến trúc gọn trên, toàn bộ P1 và P2 hoàn toàn có thể hoàn thành trong D8).*

## 3. Phê duyệt

| Vai trò | Họ tên | Chữ ký, ngày |
|---|---|---|
| Quản đốc (Process Owner) | Bà Nguyễn Thị Lan | |
| Giám đốc (Sponsor) | Ông Trần Văn Minh | |
| BA | Nguyễn Anh Tuấn | |

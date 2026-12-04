# THIẾT KẾ KỸ THUẬT MODULE `mes_production_log` (ODOO 18)
### Dự án MP-ERP-01 – Công ty CP Nội thất Minh Phát (giả định)

| Thông tin | Nội dung |
|---|---|
| Mã module | `mes_production_log` |
| Đường dẫn mã nguồn | `..\odoo18\addons\mes_production_log` |
| Phiên bản Odoo | Odoo 18.0 Community / PostgreSQL 16 |
| Đặc tả đầu vào | `06b_FRD_Gap_MES.md` v1.1 (FN-10 đến FN-13), kết quả tiền kiểm `stock.scrap` ở D7 |
| Ngày khởi tạo | 03/12/2026 |

---

## 1. Cấu trúc thư mục module

```text
odoo18/addons/mes_production_log/
├── __init__.py
├── __manifest__.py
├── security/
│   ├── mes_security.xml                # Category MES, 4 nhóm quyền, 4 ir.rule (chỉ kiểm soát sở hữu)
│   └── ir.model.access.csv             # Ma trận ACL cho 4 model x 4 nhóm quyền
├── data/
│   ├── ir_sequence_data.xml            # Sequence LOG/%(year)s/0001 và QC/%(year)s/0001
│   └── ir_config_parameter_data.xml    # Tham số động: max_over_ratio=1.5, diff_alert_threshold=5.0
├── models/
│   ├── __init__.py                     # Import log & qc trước defect_comparison để đảm bảo thứ tự tạo bảng
│   ├── mes_production_log.py           # FN-10: Nhật ký sản xuất theo ca (mail.thread)
│   ├── mes_qc_inspection.py            # FN-11: Phiếu kiểm lỗi QC & đồng bộ stock.scrap (mail.thread)
│   └── mes_defect_comparison.py        # FN-12: SQL View đối chiếu Tổ trưởng – QC (2 CTE + FULL OUTER JOIN)
├── wizard/
│   ├── __init__.py
│   └── mes_reopen_wizard.py            # OQ-03: Wizard mở lại phiếu đã xác nhận kèm ghi Chatter (chỉ Quản đốc)
├── views/
│   ├── mes_production_log_views.xml    # Form (mobile-friendly), List, Search, Pivot, Graph, Actions
│   ├── mes_qc_inspection_views.xml     # Form, List, Search, Pivot (SUM only), Graph, Actions
│   ├── mes_defect_comparison_views.xml # List (tô đỏ is_alert), Search (Group By MO), Pivot, Action
│   ├── mes_reopen_wizard_views.xml     # Form modal nhập lý do mở lại
│   └── mes_menus.xml                   # Menu gốc "Sản xuất Xưởng (MES)" + 3 nhánh con
└── static/
    └── description/
        └── icon.png                    # Icon hiển thị trên Apps
```

---

## 2. Thiết kế chi tiết các cơ chế kỹ thuật trọng tâm

| Thành phần | Quy tắc nghiệp vụ / FRD | Cách cài đặt trong code Odoo 18 |
|---|---|---|
| **Múi giờ ca làm việc (`shift`)** | FN-10 (`Asia/Ho_Chi_Minh`) | `fields.Datetime.context_timestamp(self.with_context(tz='Asia/Ho_Chi_Minh'), fields.Datetime.now())` → `< 14` trả `'ca1'`, `>= 14` trả `'ca2'` |
| **Domain công đoạn Tổ trưởng** | FN-10 (tránh chọn `WC-QC`) | `workcenter_id` có `domain="[('code', '!=', 'WC-QC')]"` |
| **Tính lũy kế & chặn 150%** | URD-16, OQ-01, BR07 | `qty_logged_before` cộng **cả `draft` và `confirmed`** trên cùng `(production_id, workcenter_id)`, dùng `self._origin.id` loại trừ bản ghi đang sửa để tránh lỗi `NewId`. Đọc `mes_production_log.max_over_ratio` (mặc định `1.5`) từ `ir.config_parameter`. Vượt 100% hiện banner cảnh báo + bắt buộc `over_mo_reason`; vượt `150%` ném `ValidationError` |
| **Dừng máy 5 lý do** | URD-17, OQ-04 | `downtime_min >= 0`; nếu `> 0` bắt buộc chọn `downtime_reason` (5 mục gồm `mat_dien`); nếu chọn `khac` bắt buộc `downtime_note` |
| **Khóa sửa/xóa phiếu `confirmed`** | URD-18, FN-13 (tránh bẫy `AccessError`) | `ir.rule` **chỉ kiểm tra quyền sở hữu** (`leader_id`/`inspector_id == user.id`). Override `write()` và `unlink()` chặn sửa/xóa bản ghi `state == 'confirmed'`, chỉ cho qua khi có context `mes_allow_state_change=True` (từ `action_confirm()` hoặc `mes.reopen.wizard`) hoặc khi cập nhật nội bộ `scrap_id` / trường chatter |
| **Mặc định QC & Nhập nhanh** | URD-20, OQ-05, NFR-01 | `workcenter_id` trên `mes.qc.inspection` mặc định tìm `mrp.workcenter` có `code == 'WC-QC'`. `@api.onchange('qty_checked', 'qty_defect')` tự tính `qty_pass = max(0, qty_checked - qty_defect)` và reset `disposition = 'none'`, `defect_reason = False` khi `qty_defect == 0` |
| **Đồng bộ `stock.scrap`** | URD-22, tiền kiểm D7 | Nút `action_create_scrap()` (chỉ hiện khi `state == 'confirmed'`, `disposition == 'scrap'`, `qty_defect > 0`, `not scrap_id`) tạo bản ghi `stock.scrap` ở trạng thái `draft` với đầy đủ các trường đã kiểm chứng (`product_id`, `scrap_qty`, `product_uom_id`, `production_id`, `location_id`, `scrap_location_id`, `origin`), gắn ngược `scrap_id` và mở Form `stock.scrap` để QC kiểm tra tồn rồi bấm `Validate` (`action_validate()`). Field `scrap_state` (`related='scrap_id.state'`) chặn mở lại phiếu QC khi `scrap_state == 'done'` |
| **Báo cáo tỷ lệ lỗi chính thức** | URD-24, BR10, FN-12 12.2 | Chỉ lấy từ `mes.qc.inspection` (`state == 'confirmed'`). `<pivot>` chỉ đặt `qty_checked` và `qty_defect` làm measure (`SUM`), **không dùng `AVG`** cho `defect_rate` |
| **SQL View đối chiếu** | URD-23, OQ-02, FN-12 12.3 | `mes.defect.comparison` (`_auto = False`): 2 CTE `GROUP BY production_id, date, shift` độc lập (`state = 'confirmed'`) → `FULL OUTER JOIN` → `ROW_NUMBER() OVER (...) AS id`. `diff_rate` có `CASE WHEN qty_checked_qc > 0 ... ELSE 0.0 END` (tránh chia 0). `is_alert` đọc ngưỡng động từ `ir_config_parameter` (`mes_production_log.diff_alert_threshold`, dự phòng `5.0`) |

---

## 3. Kế hoạch cài đặt & kiểm thử nhanh trên `minhphat_prod` (D8)
1. Khởi động lại container web để Odoo quét addon mới: `docker compose restart web`.
2. Bật Developer Mode (`http://localhost:8069/odoo/apps?debug=1`) → **Update Apps List** → tìm **Quản lý Sản xuất Xưởng (MES) – Minh Phát** (`mes_production_log`) → bấm **Activate**.
3. Tạo 4 tài khoản kiểm thử nội bộ (dùng cho cả D8 smoke test và D9 UAT):
   - `quandoc@minhphat.vn` (Quản đốc – `MES: Quản đốc` + `Manufacturing / Administrator`)
   - `totruong1@minhphat.vn`, `totruong2@minhphat.vn` (Tổ trưởng – `MES: Tổ trưởng` + `Manufacturing / User`)
   - `qc@minhphat.vn` (QC – `MES: Nhân viên QC` + `Manufacturing / User`)
   - `giamdoc@minhphat.vn` (Giám đốc – `MES: Xem báo cáo` + `Manufacturing / User`)
4. Chạy Smoke Test 7 kịch bản (chi tiết trong `00_Nhat_ky\D8_Code_Module_MES.md`) và chụp ảnh bằng chứng lưu vào `09_Module_MES\screenshots\`.

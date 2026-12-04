# KẾ HOẠCH KIỂM THỬ NGHIỆM THU NGƯỜI DÙNG (UAT PLAN)
### Dự án MP-ERP-01 – Công ty CP Nội thất Minh Phát (giả định)

| Thông tin | Nội dung |
|---|---|
| Phiên bản | 1.0 |
| Ngày lập | 03/12/2026 |
| Người soạn | Nguyễn Anh Tuấn – BA |
| Người phê duyệt (giả định) | Bà Nguyễn Thị Lan – Quản đốc xưởng (Process Owner) |
| Môi trường UAT | Odoo 18.0 Community + PostgreSQL 16 (Docker), Database `minhphat_prod`, đã cài `mes_production_log` v18.0.1.0.0 |
| Tài liệu căn cứ | `05_URD.md` v1.2 (30 URD), `06a_FRD_Chuan.md` v1.1 (FN-01–09), `06b_FRD_Gap_MES.md` v1.1 (FN-10–15) |

---

## 1. Mục tiêu và Phạm vi UAT
- **Mục tiêu:** Xác nhận toàn bộ quy trình *Đơn bán → Lệnh sản xuất 2 cấp → Mua/Nhập NVL → Sản xuất → Nhật ký ca & Kiểm lỗi QC (MES) → Báo cáo & Đối chiếu → Giao hàng → Sao lưu/Khôi phục* đáp ứng 100% tiêu chí chấp nhận (AC) trong URD trước khi bàn giao hướng dẫn sử dụng (D10) và Go-live.
- **Phạm vi kiểm thử (20 Test Case phủ 30/30 URD & 15/15 FRD):**
  - **Nhóm 1 – Phân hệ chuẩn Odoo (TC-01 đến TC-09):** BOM 2 cấp, MTO, SOP xử lý giảm/hủy đơn (R06), kiểm tra tồn & giữ chỗ, kho 1 bước, `Flexible Consumption` (`Allowed with warning` & `Blocked`), Replenishment tự sinh RFQ, Nhận hàng PO, Giao hàng/Hóa đơn minh họa, Bộ lọc MO trễ (`Late`).
  - **Nhóm 2 – Module `mes_production_log` & Phân quyền (TC-10 đến TC-18):** Nhật ký ca (múi giờ VN, loại trừ `WC-QC`, nhập nhanh mobile/tablet), Lũy kế & ngưỡng chặn 150% (OQ-01), Dừng máy 5 lý do (OQ-04), Chốt ca & Wizard Mở lại (OQ-03 + Retest `DEF-02`), Phiếu kiểm lỗi QC (OQ-05, `@api.onchange`), Đồng bộ `stock.scrap` & chặn mở lại khi `scrap_state == 'done'`, Báo cáo sản lượng & tỷ lệ lỗi chính thức (BR10, Pivot SUM), SQL View Đối chiếu Tổ trưởng – QC (OQ-02, chống chia 0), Phân quyền 4 nhóm & quyền sửa BOM.
  - **Nhóm 3 – Chuyển đổi dữ liệu & Hạ tầng (TC-19 đến TC-20):** Đối chiếu dữ liệu gốc & báo lỗi định dạng import (`URD-28`), Sao lưu và **khôi phục thực tế sang DB `minhphat_restore`** (`URD-29`).
- **Ngoài phạm vi UAT:** Tích hợp MISA, tính giá thành sản xuất, quản lý Lot/Serial, IoT, lương/chấm công.

---

## 2. Môi trường và Tài khoản kiểm thử

| Vai trò nghiệp vụ | Tài khoản đăng nhập | Phân quyền cấu hình | Phạm vi kiểm thử |
|---|---|---|---|
| Quản trị / IT | `admin@minhphat.vn` | Administrator | Cài/Upgrade, tham số `ir.config_parameter`, Backup/Restore (`TC-19, TC-20`) |
| Quản đốc (Process Owner) | `quandoc@minhphat.vn` | `MES: Quản đốc`, `MRP: Administrator` | BOM, mở lại phiếu, báo cáo, đối chiếu (`TC-01, 06, 09, 13, 16, 17, 18`) |
| Tổ trưởng Ca 1 | `totruong1@minhphat.vn` | `MES: Tổ trưởng`, `MRP: User` | Nhật ký ca, lũy kế 150%, dừng máy, xác nhận (`TC-10, 11, 12, 13, 18`) |
| Tổ trưởng Ca 2 | `totruong2@minhphat.vn` | `MES: Tổ trưởng`, `MRP: User` | Kiểm thử chéo quyền sở hữu `ir.rule` (`TC-18`) |
| Nhân viên QC | `qc@minhphat.vn` | `MES: Nhân viên QC`, `MRP: User` | Phiếu kiểm QC, đồng bộ `stock.scrap` (`TC-14, 15, 18`) |
| Giám đốc (Sponsor) | `giamdoc@minhphat.vn` | `MES: Xem báo cáo`, `MRP: User` | Chỉ xem báo cáo, không có nút Tạo/Sửa/Xóa (`TC-09, 16, 17, 18`) |
| Kinh doanh / Kho / Mua hàng | `admin@minhphat.vn` *(mô phỏng vai trò chuẩn)* | Sales / Inventory / Purchase | Đơn bán MTO, SOP R06, RFQ, Nhập/Xuất kho (`TC-01..08`) |

---

## 3. Tiêu chí Vào / Ra (Entry & Exit Criteria)

### 3.1 Tiêu chí bắt đầu UAT (Entry Criteria)
- [x] Toàn bộ 30/30 URD và 15/15 FRD đã được chốt và đồng bộ (`URD v1.2`, `FRD v1.1`).
- [x] DB sạch `minhphat_prod` đã nạp đủ dữ liệu gốc và chạy thông luồng E2E (D7 nghiệm thu đạt).
- [x] Module `mes_production_log` đã cài đặt thành công, vượt qua **7/7 Smoke Test** ở D8 và đã vá `DEF-01` (nút Mở lại) cùng `DEF-02` (HTML Chatter).
- [x] Đủ 5 tài khoản người dùng phân quyền đã được tạo.

### 3.2 Tiêu chí hoàn thành & nghiệm thu UAT (Exit Criteria)
1. **100%** Test Case gắn với yêu cầu mức **Must** (`18/18` URD Must) đạt trạng thái **Pass**.
2. **≥ 90%** tổng số Test Case (tối thiểu `18/20` TC) đạt **Pass**; không có Test Case nào ở trạng thái `Not Run`.
3. **0 lỗi mức S1 (Nghiêm trọng)** và **0 lỗi mức S2 (Cao)** còn mở (`Open`).
4. Mọi lỗi mức S3/S4 (nếu còn mở) phải có phương án xử lý tạm thời (Workaround) được Quản đốc chấp thuận trong Biên bản nghiệm thu.
5. Ma trận truy vết `11_Ma_tran_Truy_vet_RTM.xlsx` cập nhật đủ kết quả UAT cho 30/30 URD.

---

## 4. Phân loại mức độ lỗi (Defect Severity) và Quy trình xử lý

| Mức độ | Mô tả | Thời hạn xử lý | Chặn Go-live? |
|---|---|---|---|
| **S1 – Nghiêm trọng (Blocker)** | Treo hệ thống, mất/lệch dữ liệu kho, lỗi traceback chặn hoàn toàn luồng nghiệp vụ Must | Vá ngay trong ngày | **Có** |
| **S2 – Cao (Major)** | Chức năng chạy sai quy tắc nghiệp vụ (ví dụ: không chặn 150%, tính sai `diff_rate`, lộ phân quyền) | Vá trong vòng 4 giờ | **Có** |
| **S3 – Trung bình (Minor)** | Lỗi giao diện/hiển thị, thông báo khó hiểu, có cách đi vòng (ví dụ: `DEF-02` thẻ HTML thô trên Chatter) | Vá trước UAT Sign-off | Không *(nếu có workaround)* |
| **S4 – Thấp (Cosmetic)** | Lỗi chính tả nhỏ, căn lề, đề xuất cải tiến cho giai đoạn 2 | Ghi nhận backlog | Không |

**Quy trình vòng đời lỗi:** `New` → `Assigned` → `Fixed` (restart web / upgrade) → `Retest` (chạy lại đúng TC thất bại + chụp ảnh) → `Closed` (hoặc `Reopen` nếu chưa đạt). Toàn bộ lỗi ghi tập trung tại sheet `Defect_Log` trong [10b_UAT_TestCases_and_DefectLog.xlsx](10b_UAT_TestCases_and_DefectLog.xlsx).

---

## 5. Lịch thực thi UAT (D9 – 04/12/2026)

| Khung giờ (dự kiến) | Nội dung | Đầu ra |
|---|---|---|
| Phiên 1 (~1,5 giờ) | Restart Odoo nạp bản vá `DEF-02` → Chạy `TC-01` đến `TC-09` (Nghiệp vụ chuẩn Odoo + SOP R06 + Blocked) | Cập nhật kết quả + ảnh `10_UAT\screenshots\` |
| Phiên 2 (~1,5 giờ) | Chạy `TC-10` đến `TC-18` (Module MES + Báo cáo + Đối chiếu + Phân quyền + Retest `DEF-02`) | Cập nhật kết quả + đóng `DEF-02` |
| Phiên 3 (~45 phút) | Chạy `TC-19` (đối chiếu D7) và `TC-20` (Backup & Restore thực tế sang `minhphat_restore`) | Chụp ảnh DB `minhphat_restore` |
| Tổng kết (~30 phút) | Rà soát `Tong_hop_UAT`, đồng bộ `11_Ma_tran_Truy_vet_RTM.xlsx`, hoàn thiện Biên bản nghiệm thu `10c` | Sẵn sàng chốt D9 → D10 |

# HƯỚNG DẪN SỬ DỤNG MODULE MES – DÀNH CHO TỔ TRƯỞNG, QC VÀ QUẢN ĐỐC
### Dự án MP-ERP-01 – Công ty CP Nội thất Minh Phát (giả định)

| Thông tin | Nội dung |
|---|---|
| Phiên bản | 1.0 (Bản bàn giao sau nghiệm thu UAT) |
| Ngày phát hành | 04/12/2026 |
| Người biên soạn | Nguyễn Anh Tuấn – Business Analyst |
| Đối tượng áp dụng | 3 Tổ trưởng sản xuất (SH05), Nhân viên QC (SH06), Quản đốc xưởng (SH02), Giám đốc (SH01) |
| Phân hệ sử dụng | Menu **Sản xuất Xưởng (MES)** (`mes_production_log` v18.0.1.0.0) |

---

## 1. Tài khoản đăng nhập & Nguyên tắc phân quyền

| Vai trò | Tài khoản | Quyền thao tác trong Module MES |
|---|---|---|
| **Tổ trưởng** | `totruong1@minhphat.vn`, `totruong2@minhphat.vn` | Tạo, sửa nháp, xác nhận **Nhật ký sản xuất của chính mình**; chỉ xem phiếu của tổ khác và phiếu QC |
| **Nhân viên QC** | `qc@minhphat.vn` | Tạo, sửa nháp, xác nhận **Phiếu kiểm lỗi QC của chính mình** và tạo phiếu hủy kho (`Scrap`); chỉ xem Nhật ký sản xuất |
| **Quản đốc xưởng** | `quandoc@minhphat.vn` | Xem toàn bộ dữ liệu & báo cáo; **duy nhất có quyền Mở lại (`Reopen`)** phiếu đã xác nhận kèm ghi lý do vào Chatter |
| **Giám đốc / Kế hoạch** | `giamdoc@minhphat.vn` | **Chỉ xem** toàn bộ báo cáo sản lượng, tỷ lệ lỗi và đối chiếu (không có nút Tạo/Sửa/Xóa) |

*(Công nhân sản xuất không có tài khoản hệ thống; Tổ trưởng chịu trách nhiệm nhập liệu thay tổ – BR08).*

![Giao diện phân hệ Sản xuất Xưởng MES](../09_Module_MES/screenshots/01_module_installed.png)

---

## 2. Hướng dẫn cho Tổ trưởng: Nhập Nhật ký sản xuất theo ca (< 1 phút)

### 2.1 Các bước nhập phiếu trên điện thoại / máy tính bảng
1. Mở trình duyệt trên điện thoại hoặc máy tính bảng → đăng nhập → chọn menu **Sản xuất Xưởng (MES) → Nhật ký sản xuất** → bấm **New (Mới)**.
2. Hệ thống **tự điền sẵn** `Ngày sản xuất`, `Ca làm việc` (tự nhận diện theo giờ Việt Nam: `< 14h` là Ca 1, `>= 14h` là Ca 2) và `Tổ trưởng ghi nhận`.
3. Chọn **Lệnh sản xuất (MO)** đang chạy và **Công đoạn** của tổ mình (*Cắt – Pha phôi*, *Lắp ráp*, *Sơn – Hoàn thiện*; hệ thống tự ẩn `QC cuối chuyền` để tránh chọn nhầm).
4. Kiểm tra dòng **Tiến độ ghi nhận** ngay đầu phiếu (ví dụ `Đã ghi 9 / 10`).
5. Nhập **`SL đạt`**, **`SL lỗi sơ bộ`** (nếu có) và **`Thời gian dừng máy (phút)`** (nếu trong ca có sự cố).
6. Bấm lưu để giữ trạng thái `Nháp` (có thể tạo **nhiều phiếu trong cùng 1 ca** theo từng mẻ – BR05). Cuối ca rà lại và bấm nút **`Xác nhận`** để chốt số liệu đưa lên báo cáo.

![Form Nhật ký sản xuất tối ưu cho màn hình điện thoại](../10_UAT/screenshots/04_uat_tc10_mobile_form.png)

### 2.2 Lưu ý các quy tắc kiểm soát tự động
- **Cảnh báo vượt SL kế hoạch MO (> 100%):** nếu làm bù hàng hỏng khiến tổng lũy kế vượt SL MO, khung cảnh báo màu vàng sẽ bật lên và **bắt buộc nhập `Lý do vượt SL MO`** (ví dụ: *"Làm bù 2 chiếc hỏng sơn"*).
- **Chặn cứng (> 150% SL MO hoặc số âm):** để tránh lỗi gõ nhầm thừa chữ số (ví dụ gõ `100` thay vì `10`), hệ thống sẽ chặn lưu nếu tổng lũy kế vượt `150%` SL MO.
- **Dừng máy (`downtime_min > 0`):** bắt buộc chọn 1 trong **5 lý do chuẩn** (*Thiếu vật tư, Máy hỏng, Chờ sơn khô, Mất điện, Khác*). Nếu chọn **Khác**, bắt buộc nhập `Ghi chú dừng máy`.
- **Sau khi bấm `Xác nhận`:** phiếu chuyển xanh (`Đã xác nhận`) và **khóa sửa/xóa**. Nếu phát hiện nhập nhầm, báo Quản đốc mở lại phiếu.

![Kiểm tra cảnh báo vượt SL MO và dừng máy](../09_Module_MES/screenshots/02_smoke_log_validation.png)

---

## 3. Hướng dẫn cho Nhân viên QC: Lập Phiếu kiểm lỗi & Hủy hàng (Scrap)

### 3.1 Các bước lập Phiếu kiểm lỗi QC
1. Vào menu **Sản xuất Xưởng (MES) → Phiếu kiểm lỗi QC** → bấm **New (Mới)**.
2. Hệ thống tự mặc định **Công đoạn = `QC cuối chuyền`** (OQ-05). **Lưu ý quan trọng:**
   - Nếu kiểm thấy lỗi xác định rõ phát sinh từ khâu nào (ví dụ *Sơn – Hoàn thiện*), hãy **đổi Công đoạn sang đúng khâu gây lỗi** để báo cáo tỷ lệ lỗi chính xác.
   - **Quy ước Ngày & Ca (tránh lệch giả trên bảng đối chiếu):** nếu lô hàng sản xuất ở Ca 1 nhưng sang Ca 2 mới kiểm, hãy chọn đúng **Ngày và Ca sản xuất của lô hàng đó**.
3. Chọn `Lệnh sản xuất (MO)`, nhập **`SL kiểm tra`** và **`SL lỗi chính thức`** → hệ thống **tự động tính `SL đạt` và `Tỷ lệ lỗi (%)`**.
4. Nếu `SL lỗi > 0`: bắt buộc chọn **Lý do lỗi** (*Nứt gỗ, Sai kích thước, Lỗi sơn, Thiếu phụ kiện, Khác*) và **Hướng xử lý** (*Làm lại* hoặc *Hủy - Scrap*). Nếu `SL lỗi = 0`, hệ thống tự bỏ qua các ô lỗi.
5. Bấm **`Xác nhận`** để ghi nhận vào nguồn tỷ lệ lỗi chính thức của xưởng (BR10).

### 3.2 Tạo phiếu hủy kho (Scrap) đồng bộ tồn kho
- Với phiếu QC đã `Xác nhận` có hướng xử lý là **`Hủy (Scrap)`**, bấm nút màu vàng **`Tạo phiếu hủy (Scrap)`** trên thanh công cụ.
- Hệ thống tự tạo phiếu `stock.scrap` nháp đã điền sẵn *Sản phẩm, Số lượng lỗi, MO, Mã phiếu QC*, đồng thời gắn liên kết ngược lên nút thông minh **Phiếu hủy** trên phiếu QC.
- Kiểm tra `Source Location` và bấm **`Validate`** trên phiếu hủy để trừ tồn kho chính xác. Khi `Trạng thái phiếu hủy = Hoàn tất (Done)`, phiếu QC sẽ bị khóa không cho mở lại để bảo toàn tồn kho.

![Phiếu kiểm lỗi QC liên kết đồng bộ phiếu hủy Scrap](../09_Module_MES/screenshots/04_smoke_qc_scrap.png)

---

## 4. Hướng dẫn cho Quản đốc & Giám đốc: Mở lại phiếu và Xem 3 Báo cáo

### 4.1 Mở lại phiếu đã xác nhận (chỉ Quản đốc)
1. Mở phiếu Nhật ký (hoặc phiếu QC chưa hủy kho `Done`) ở trạng thái `Đã xác nhận`.
2. Bấm nút **`Mở lại`** → nhập **Lý do mở lại** vào hộp thoại → bấm **`Xác nhận mở lại`**.
3. Phiếu trở về trạng thái `Nháp` để Tổ trưởng/QC chỉnh sửa, đồng thời hệ thống tự động lưu vết tên Quản đốc + lý do vào lịch sử **Chatter** bên phải.

![Quản đốc mở lại phiếu và lưu vết rõ ràng trên Chatter](../10_UAT/screenshots/05_uat_tc13_tc15_chatter_fixed.png)

### 4.2 Xem 3 Báo cáo quản trị thời gian thực (Menu *Báo cáo*)
1. **Sản lượng theo ca & công đoạn:** chỉ tổng hợp các Nhật ký đã `Xác nhận`, nhóm theo Công đoạn × Ngày × Ca (gồm tổng SL đạt và tổng phút dừng máy).
2. **Tỷ lệ lỗi chính thức (QC):** nguồn dữ liệu duy nhất là Phiếu kiểm QC (tuyệt đối không cộng trùng lỗi sơ bộ của Tổ trưởng – BR10). Trên bảng Pivot, xem tổng `SL kiểm` và `SL lỗi` để tính tỷ lệ lỗi có trọng số `SUM(SL lỗi) / SUM(SL kiểm)`; trên danh sách có sẵn bộ lọc nhanh **`Tỷ lệ lỗi > 5%`**.
3. **Đối chiếu lỗi Tổ trưởng – QC:** so sánh tổng lỗi sơ bộ của Tổ trưởng với tổng lỗi chính thức của QC theo từng `(MO, Ngày, Ca)` (có sẵn **`Nhóm theo: Lệnh sản xuất (MO)`** để xem tổng toàn lệnh).
   > [!TIP]
   > **Cách đọc dòng tô đỏ (`Cảnh báo lệch > 5%`):** Dòng tô đỏ là **cờ cảnh báo để Quản đốc rà soát nguyên nhân** (ví dụ: Tổ Cắt đã loại bỏ phôi lỗi trước khi chuyển sang Sơn nên QC cuối chuyền không nhìn thấy phần lỗi đó), **không tự động kết luận sai phạm** của nhân sự.

![Báo cáo đối chiếu lỗi Tổ trưởng và QC tô đỏ dòng vượt ngưỡng 5%](../09_Module_MES/screenshots/05_smoke_reports_comparison.png)

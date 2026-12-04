# BIÊN BẢN NGHIỆM THU KIỂM THỬ NGƯỜI DÙNG (UAT SIGN-OFF)
### Dự án MP-ERP-01 – Công ty CP Nội thất Minh Phát (giả định)

| Thông tin | Nội dung |
|---|---|
| Số biên bản | UAT-SIGNOFF-01 |
| Ngày lập | 04/12/2026 |
| Hệ thống nghiệm thu | Odoo 18.0 Community + Module `mes_production_log` v18.0.1.0.0 trên DB `minhphat_prod` |
| Hồ sơ đính kèm | `10a_Ke_hoach_UAT.md`, `10b_UAT_TestCases_and_DefectLog.xlsx`, `11_Ma_tran_Truy_vet_RTM.xlsx`, thư mục ảnh `10_UAT\screenshots\` |
| Trạng thái | **ĐẠT – ĐÃ NGHIỆM THU (20/20 TC Pass – 100%, 0 lỗi mở)** |

> [!NOTE]
> Toàn bộ kết quả kiểm thử dưới đây được thực thi thực tế trên database `minhphat_prod` (Odoo 18.0 Community + module `mes_production_log` v18.0.1.0.0) và có bằng chứng ảnh chụp đối chiếu đầy đủ. Doanh nghiệp và danh sách người ký là giả định theo phạm vi dự án portfolio.

---

## 1. Tổng hợp kết quả kiểm thử UAT

*(Đối chiếu trực tiếp với sheet `Tong_hop_UAT` trong `10b_UAT_TestCases_and_DefectLog.xlsx`)*

| Chỉ tiêu | Kế hoạch | Thực tế đạt (Pass) | Không đạt (Fail) | Tỷ lệ đạt | Tiêu chí Exit | Kết luận |
|---|---|---|---|---|---|---|
| Tổng số Test Case | 20 | **20** | **0** | **100,0%** | ≥ 90% | ☑ **Đạt** |
| Test Case nhóm **Must** (18 URD Must) | 11 | **11** | **0** | **100,0%** | **100%** | ☑ **Đạt** |
| Test Case nhóm **Should / Could** | 9 | **9** | **0** | **100,0%** | ≥ 85% | ☑ **Đạt** |
| Độ phủ Truy vết URD → FRD → TC | 30/30 | **30/30** | **0** | **100,0%** | 100% | ☑ **Đạt** |

---

## 2. Tổng hợp quản lý lỗi (Defect Summary)

| Mã lỗi | Mức độ | Mô tả ngắn | Trạng thái | Ghi chú kiểm tra lại (Retest) |
|---|---|---|---|---|
| `DEF-01` | S2 – Cao | Bấm **Mở lại** trên phiếu cũ `confirmed` (`LOG/2026/0003`) bị chặn `Invalid fields: Lý do vượt SL MO` khi có phiếu mới làm vượt SL MO | **Closed** | Đã vá ở View + Model + Wizard; kiểm thử lại **Pass** ở D8 và xác nhận lại tại `TC-13` (04/12/2026) |
| `DEF-02` | S3 – Trung bình | Chatter hiển thị thô thẻ HTML `<b>`, `<br/>` khi Quản đốc mở lại phiếu hoặc QC tạo phiếu Scrap | **Closed** | Đã vá bọc `markupsafe.Markup`; Retest **Pass** trên cả `LOG/2026/0003` (`TC-13`) và `QC/2026/0002` (`TC-15`) ngày 04/12/2026 (`05_uat_tc13_tc15_chatter_fixed.png`) |

- **Số lỗi S1 (Nghiêm trọng) còn mở:** `0` (Tiêu chí: `0`) — ☑ Đạt
- **Số lỗi S2 (Cao) còn mở:** `0` (Tiêu chí: `0`) — ☑ Đạt
- **Số lỗi S3/S4 còn mở:** `0` — ☑ Đạt

---

## 3. Các điểm lưu ý vận hành bàn giao sang D10 (Đào tạo & Go-live)
1. **SOP phối hợp Kinh doanh – Kế hoạch (R06 / `URD-03`):** khi khách giảm SL hoặc hủy đơn bán, Kế hoạch lọc MO theo `Source = mã đơn bán`, xử lý thủ công, ghi Chatter và bấm `Mark Done` đóng cảnh báo `Exception`.
2. **Quy ước nhập Ngày/Ca của QC (`URD-23` / `OQ-05`):** khi kiểm lô hàng vắt sang ca sau, QC nhập đúng Ngày và Ca sản xuất của lô để bảng đối chiếu Tổ trưởng – QC không báo lệch giả; dòng tô đỏ (`> 5%`) là cờ cảnh báo rà soát nguyên nhân.
3. **Thuế VAT 10% mặc định gói Việt Nam:** khi chạy Replenishment/Invoice, hệ thống tự tính VAT 10% trên đơn mua và hóa đơn minh họa.
4. **Hạng mục giữ cho Giai đoạn 2:** tích hợp hóa đơn với MISA (`BR09`), tự động cảnh báo hủy MO theo SO (`OQ-06`), quản lý Lot/Serial và tính giá thành.

---

## 4. Kết luận và Xác nhận nghiệm thu (Sign-off)

Căn cứ kết quả kiểm thử trên, các bên thống nhất:
- [x] **Chấp nhận nghiệm thu UAT (Approved for Go-live):** Hệ thống đáp ứng đầy đủ tiêu chí Exit Criteria (20/20 TC Pass, 30/30 URD Pass, 0 lỗi S1–S4 mở), đủ điều kiện chuyển sang giai đoạn **Đào tạo người dùng & Bàn giao tài liệu hướng dẫn (D10)**.
- [ ] **Chấp nhận có điều kiện (Conditional Sign-off):** *(Không áp dụng)*.

| Vai trò | Họ tên (giả định) | Xác nhận | Ngày ký |
|---|---|---|---|
| **Nhà tài trợ (Sponsor)** | Ông Trần Văn Minh – Giám đốc | | 04/12/2026 |
| **Chủ sở hữu quy trình (Process Owner)** | Bà Nguyễn Thị Lan – Quản đốc xưởng | | 04/12/2026 |
| **Đại diện Key Users** | Anh Phạm Đức Hải (Kế hoạch), Chị Lê Thu Hà (Kho), Anh Đỗ Văn Tùng (Tổ trưởng), Chị Vũ Thị Mai (QC) | | 04/12/2026 |
| **Business Analyst (Chủ trì UAT)** | Nguyễn Anh Tuấn | | 04/12/2026 |

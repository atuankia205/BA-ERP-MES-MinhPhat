# PROJECT BRIEF
## Dự án số hóa quy trình Lệnh sản xuất – Xuất kho NVL – Báo cáo sản lượng theo ca
### Công ty CP Nội thất Minh Phát (giả định)

| Thông tin | Nội dung |
|---|---|
| Mã dự án | MP-ERP-01 |
| Phiên bản tài liệu | 1.0 |
| Người soạn | Nguyễn Anh Tuấn – Business Analyst |
| Ngày soạn | 25/11/2026 |
| Người phê duyệt (giả định) | Ông Trần Văn Minh – Giám đốc |
| Trạng thái | Bản nháp, chờ phê duyệt |

**Lịch sử thay đổi**

| Phiên bản | Ngày | Người sửa | Nội dung |
|---|---|---|---|
| 1.0 | 25/11/2026 | Nguyễn Anh Tuấn | Tạo mới |

> [!NOTE]
> Đây là dự án học tập. Tên doanh nghiệp, nhân sự và toàn bộ số liệu đều là **giả định**, được xây dựng dựa trên đặc điểm chung của các xưởng nội thất vừa và nhỏ tại Việt Nam.

---

## 1. Giới thiệu doanh nghiệp

| Hạng mục | Mô tả |
|---|---|
| Tên | Công ty Cổ phần Nội thất Minh Phát |
| Ngành | Sản xuất nội thất gỗ công nghiệp cho văn phòng và trường học |
| Địa điểm | Văn phòng tại Hà Nội; xưởng sản xuất khoảng 2.500 m² tại một khu công nghiệp ngoại thành Hà Nội |
| Nhân sự | 45 người, gồm 32 công nhân sản xuất chia thành 3 tổ: **Cắt – Pha phôi**, **Lắp ráp**, **Sơn – Hoàn thiện** |
| Mô hình | Sản xuất theo đơn hàng (Make-to-Order). Khách hàng là doanh nghiệp (B2B): văn phòng, trường học, nhà thầu nội thất |
| Sản lượng | Khoảng 600 sản phẩm mỗi tháng |
| Ca làm việc | 2 ca: Ca 1 (06:00–14:00), Ca 2 (14:00–22:00) |
| Hệ thống hiện tại | Excel (kế hoạch, kho), MISA (kế toán), Zalo (báo cáo sản xuất), sổ tay (QC) |

**Sản phẩm chính trong phạm vi dự án**

| Mã | Tên sản phẩm | Quy cách | Cấu trúc |
|---|---|---|---|
| BLV-120 | Bàn làm việc | 1200 × 600 × 750 mm | Mặt bàn (bán thành phẩm) + khung chân sắt + phụ kiện |
| GVP-01 | Ghế gỗ văn phòng | 450 × 500 × 900 mm | Mặt ngồi, tựa lưng, chân gỗ, phụ kiện |
| THS-02 | Tủ hồ sơ 2 cánh | 800 × 400 × 1800 mm | Thân tủ, cánh tủ, đợt tủ, bản lề, tay nắm |

## 2. Hiện trạng và vấn đề

### 2.1 Quy trình hiện tại (tóm tắt)
1. Nhân viên kinh doanh nhận đơn, gửi file Excel cho bộ phận kế hoạch qua Zalo/email.
2. Nhân viên kế hoạch tự tính nhu cầu NVL bằng Excel rồi lập "Lệnh sản xuất" dạng file in.
3. Tổ trưởng cầm lệnh xuống kho. Thủ kho xuất NVL theo phiếu viết tay và cuối ngày mới nhập lại vào Excel.
4. Các tổ sản xuất qua từng công đoạn. Cuối ca, tổ trưởng nhắn sản lượng vào nhóm Zalo.
5. QC kiểm tra cuối dây chuyền, ghi lỗi vào sổ tay.
6. Thành phẩm nhập kho, kế toán xuất hóa đơn trên MISA.

### 2.2 Danh sách vấn đề

| Mã | Vấn đề | Nguyên nhân | Tác động (giả định) |
|---|---|---|---|
| P01 | Tồn kho NVL trên sổ không khớp thực tế | Phiếu xuất viết tay, cuối ngày mới nhập Excel | Chênh lệch khoảng 8% khi kiểm kê |
| P02 | Thiếu NVL giữa ca | Không có cảnh báo tồn tối thiểu, mua hàng bị động | Khoảng 6 lần/tháng phải dừng chờ vật tư |
| P03 | Xuất NVL vượt định mức mà không ai biết | Không có định mức (BOM) chuẩn trong hệ thống | Hao hụt gỗ ván vượt khoảng 4% so với định mức |
| P04 | Lập lệnh sản xuất tốn thời gian, dễ sai | Tính nhu cầu NVL thủ công bằng Excel | Khoảng 2 giờ/ngày; có lần đặt sai số lượng |
| P05 | Lãnh đạo không biết đơn hàng đang ở công đoạn nào | Thông tin nằm rải rác trên Zalo | Khách hỏi tiến độ mà không trả lời được ngay |
| P06 | Không có số liệu lỗi theo công đoạn hay theo ca | QC ghi sổ tay, không tổng hợp được | Không xác định được công đoạn gây lỗi nhiều nhất |
| P07 | Báo cáo sản lượng chậm | Tổng hợp thủ công từ tin nhắn Zalo | Báo cáo ngày hôm trước có muộn nhất vào khoảng 10:00 hôm sau |
| P08 | Không theo dõi được thời gian dừng máy | Không có nơi ghi nhận | Không có cơ sở để cải tiến năng suất |

## 3. Mục tiêu dự án

### 3.1 Mục tiêu nghiệp vụ
- **MT1:** Đưa toàn bộ luồng *Đơn bán → Lệnh sản xuất → Xuất NVL → Sản xuất → Nhập thành phẩm → Giao hàng* lên một hệ thống thống nhất (Odoo).
- **MT2:** Chuẩn hóa định mức NVL (BOM) và quy trình công đoạn (routing) cho 3 sản phẩm chính.
- **MT3:** Tự động cảnh báo và đề xuất mua NVL khi tồn kho xuống dưới mức tối thiểu.
- **MT4:** Ghi nhận sản lượng, lỗi và thời gian dừng máy **theo ca, theo công đoạn** để phục vụ quản lý xưởng (phần MES).

### 3.2 KPI mục tiêu (giả định, đo sau 3 tháng vận hành)

| KPI | Hiện tại | Mục tiêu | Liên quan |
|---|---|---|---|
| Chênh lệch tồn kho NVL (sổ sách so với thực tế) | ~8% | < 2% | P01 |
| Số lần dừng sản xuất vì thiếu NVL | ~6 lần/tháng | ≤ 1 lần/tháng | P02 |
| Thời gian lập lệnh sản xuất | ~2 giờ/ngày | < 30 phút/ngày | P04 |
| Tỷ lệ ca có số liệu sản lượng và lỗi trên hệ thống | 0% | 100% | P06, P07 |
| Thời điểm có báo cáo sản lượng | ~10:00 hôm sau | Ngay khi kết thúc ca | P07 |

## 4. Phạm vi

### 4.1 Trong phạm vi

| Phân hệ Odoo | Nội dung |
|---|---|
| Sales | Báo giá, đơn bán cho 3 sản phẩm MTO |
| Manufacturing | BOM 2 cấp, 4 Work Center, routing, lệnh sản xuất, work order |
| Inventory | Kho NVL và kho thành phẩm, xuất NVL cho sản xuất, nhập thành phẩm, giao hàng, quy tắc tồn tối thiểu |
| Purchase | RFQ tự sinh, đơn mua, nhận hàng |
| Invoicing | Hóa đơn bán và hóa đơn mua ở mức minh họa luồng |
| Module tự phát triển `mes_production_log` | Hai model: *Nhật ký sản xuất* (Tổ trưởng: sản lượng đạt, lỗi sơ bộ, dừng máy theo ca và công đoạn) và *Phiếu kiểm lỗi QC* (lỗi chính thức, lý do, hướng xử lý); báo cáo tỷ lệ lỗi và sản lượng |

### 4.2 Ngoài phạm vi
- Tính giá thành sản phẩm, kế toán chi phí, tích hợp với MISA.
- Lương, chấm công, nhân sự.
- Bảo trì máy móc, kết nối máy hoặc IoT, thu thập dữ liệu thời gian thực từ thiết bị.
- Lập kế hoạch năng lực chi tiết (APS), quản lý lô hoặc số serial.
- Các sản phẩm ngoài 3 mã kể trên.

## 5. Giả định và ràng buộc

| Loại | Nội dung |
|---|---|
| Giả định | Xưởng có máy tính hoặc máy tính bảng tại khu vực kho và mỗi tổ sản xuất |
| Giả định | Định mức NVL do Quản đốc cung cấp và xác nhận |
| Giả định | Kế toán tiếp tục dùng MISA; hóa đơn trên Odoo chỉ dùng để minh họa luồng |
| Ràng buộc | Dùng **Odoo 18 Community** (miễn phí), nên không có các app Quality, Shop Floor, PLM (chỉ có ở Enterprise) |
| Ràng buộc | Thời gian dự án: 10 ngày làm việc, 1 BA kiêm cấu hình và phát triển module |
| Ràng buộc | Triển khai on-premise bằng Docker trên máy chủ nội bộ |

## 6. Đầu ra và kế hoạch

| # | Đầu ra | Ngày hoàn thành |
|---|---|---|
| 01 | Project Brief, danh sách stakeholder, bảng thuật ngữ | 25/11 |
| 02–03 | Biên bản khảo sát, BPMN As-Is | 26/11 |
| 03–04 | BPMN To-Be, bảng Fit-Gap | 27/11 |
| 05 | URD | 30/11 |
| 06 | FRD (phần chuẩn) | 30/11 |
| 06–07 | FRD (phần gap), mẫu chuyển dữ liệu | 01/12 |
| 08 | Hệ thống Odoo đã cấu hình | 02/12 |
| 09 | Module `mes_production_log` | 03/12 |
| 10–11 | Hồ sơ UAT, ma trận truy vết | 04/12 |
| 12–13 | Hướng dẫn sử dụng, slide đào tạo, hồ sơ Portfolio | 05/12 |

## 7. Tiêu chí thành công của dự án
1. URD và FRD được các key user "phê duyệt" (mô phỏng bằng biên bản xác nhận).
2. Chạy thông luồng end-to-end trên Odoo với dữ liệu thật của 3 sản phẩm, **không cần thao tác ngoài hệ thống**.
3. 100% test case mức ưu tiên Must đạt (Pass) trong UAT.
4. Có hướng dẫn sử dụng cho 2 vai trò dùng hệ thống nhiều nhất: Thủ kho và Tổ trưởng.

## 8. Rủi ro chính

| Rủi ro | Khả năng | Ảnh hưởng | Cách xử lý |
|---|---|---|---|
| Thiếu tính năng QC và Shop Floor trên bản Community | Chắc chắn | Trung bình | Phát triển module `mes_production_log` |
| Định mức NVL ban đầu chưa chính xác | Trung bình | Cao | Cho phép điều chỉnh BOM; theo dõi chênh lệch khi xuất vượt |
| Tổ trưởng ngại nhập liệu trên máy | Cao | Cao | Thiết kế màn hình nhập tối giản (dưới 1 phút/ca), có tài liệu và buổi đào tạo |
| Chuyển dữ liệu từ Excel bị sai | Trung bình | Cao | Dùng mẫu import chuẩn, kiểm tra và đối chiếu sau khi import |

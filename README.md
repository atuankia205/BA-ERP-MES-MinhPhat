# Dự án: Số hóa quy trình sản xuất cho Xưởng Nội thất Minh Phát (giả định) – Odoo 18

> Dự án portfolio cá nhân của vị trí **Business Analyst (ERP/MES)**. Doanh nghiệp, nhân sự và mọi số liệu trong dự án đều là **giả định** để phục vụ học tập.

- **BA:** Nguyễn Anh Tuấn
- **Thời gian:** 25/11/2026 – 05/12/2026 (10 ngày làm việc, có 1 ngày nghỉ 28/11; gồm cả thứ Bảy và Chủ nhật)
- **Nền tảng:** Odoo 18 Community chạy trên Docker (dùng lại thư mục `..\odoo18`), các phân hệ Sales, Purchase, Inventory, Manufacturing, Invoicing, cùng module tự phát triển `mes_production_log`

## Cấu trúc thư mục

| Thư mục | Nội dung | Ngày |
|---|---|---|
| `01_Project_Brief/` | Project Brief, danh sách stakeholder và ma trận RACI, bảng thuật ngữ | D1 |
| `02_Khao_sat/` | Bộ câu hỏi và biên bản khảo sát (giả định) | D2 |
| `03_Quy_trinh/` | Sơ đồ BPMN As-Is / To-Be (Draw.io và PNG) | D2–D3 |
| `04_Fit_Gap/` | Bảng phân tích Fit-Gap | D3 |
| `05_URD/` | Tài liệu yêu cầu người dùng (URD) | D4 |
| `06_FRD/` | Tài liệu đặc tả chức năng (FRD), gồm phần chuẩn và phần gap | D5–D6 |
| `07_Data_Migration/` | Mẫu import dữ liệu (sản phẩm, BOM, nhà cung cấp, tồn đầu kỳ) | D6 |
| `08_Odoo_Config/` | Nhật ký cấu hình, ảnh chụp màn hình, file backup DB | D7 |
| `09_Module_MES/` | Ghi chú phát triển (code nằm ở `..\odoo18\addons\mes_production_log`) | D8 |
| `10_UAT/` | Kế hoạch UAT, test case, log lỗi, biên bản nghiệm thu | D9 |
| `11_Traceability/` | Ma trận truy vết URD → FRD → Test case | D9 |
| `12_Huong_dan_su_dung/` | Hướng dẫn sử dụng và slide đào tạo | D10 |
| `13_Portfolio/` | Video demo, nội dung đưa lên portfolio và CV | D10 |
| `00_Nhat_ky/` | Hướng dẫn và nhật ký làm việc từng ngày | Hằng ngày |

## Tiến độ

| Ngày | Ngày làm | Công việc | Trạng thái |
|---|---|---|---|
| D1 | 25/11 (T4) | Project Brief, stakeholder, thuật ngữ, khám phá Odoo MRP | Hoàn thành |
| D2 | 26/11 (T5) | Khảo sát, BPMN As-Is, danh sách vấn đề | Hoàn thành |
| D3 | 27/11 (T6) | BPMN To-Be, Fit-Gap | Hoàn thành (đã kiểm chứng R06, R16) |
| D4 | 29–30/11 | URD | Hoàn thành (đã chốt OQ-01 đến OQ-06) |
| D5 | 30/11 (T2) | FRD phần chuẩn | Hoàn thành (đã đối chiếu thực tế R06 & đồng bộ URD) |
| D6 | 01/12 (T3) | FRD phần gap, mẫu chuyển dữ liệu | Hoàn thành (đã QA Review chéo & đồng bộ 100%) |
| D7 | 02/12 (T4) | Cấu hình Odoo, chạy thông end-to-end | Hoàn thành (DB `minhphat_prod`, 9 ảnh, backup `.zip`, báo cáo nghiệm thu) |
| D8 | 03/12 (T5) | Code module `mes_production_log` | Hoàn thành (Pass 7/7 Smoke Test, 7 ảnh, đã vá Markup Chatter) |
| D9 | 04/12 (T6) | UAT, ma trận truy vết, nghiệm thu | Hoàn thành (20/20 TC Pass, 30/30 URD Pass, 0 lỗi mở, backup D9) |
| D10 | 05/12 (T7) | Hướng dẫn sử dụng, slide, video, portfolio | ✅ Đã soạn xong tài liệu bàn giao, slide đào tạo & Portfolio/CV |

> Tài liệu viết bằng Markdown để dễ sửa và đưa lên GitHub/portfolio. Đến D10 sẽ xuất sang Word/PDF.

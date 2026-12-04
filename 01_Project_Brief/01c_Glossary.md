# BẢNG THUẬT NGỮ (GLOSSARY)
### Dự án MP-ERP-01

Bảng này dùng chung cho tất cả tài liệu trong dự án. Cột "Trên Odoo 18" ghi tên menu hoặc nút bằng tiếng Anh, để đối chiếu khi cấu hình và viết FRD.

## 1. Thuật ngữ sản xuất và kho

| Thuật ngữ | Tiếng Anh | Giải thích | Trên Odoo 18 |
|---|---|---|---|
| ERP | Enterprise Resource Planning | Hệ thống quản lý tổng thể doanh nghiệp (bán hàng, mua hàng, kho, sản xuất, kế toán…) trên một cơ sở dữ liệu chung | Odoo |
| MES | Manufacturing Execution System | Hệ thống điều hành sản xuất tại xưởng: theo dõi thực hiện lệnh, sản lượng, lỗi, dừng máy theo thời gian thực. Trong dự án này được mô phỏng bằng module `mes_production_log` | Module tự viết |
| MRP | Manufacturing Resource Planning | Hoạch định nhu cầu sản xuất và vật tư; cũng là tên phân hệ sản xuất của Odoo | Manufacturing |
| Nguyên vật liệu (NVL) | Component / Raw material | Vật tư đầu vào: ván gỗ, khung sắt, ốc vít, sơn… | Product, tab Inventory |
| Bán thành phẩm | Semi-finished product | Sản phẩm trung gian, ví dụ "Mặt bàn đã cắt dán cạnh" | Product có BOM riêng |
| Thành phẩm | Finished product | Sản phẩm hoàn chỉnh để bán, ví dụ BLV-120 | Product |
| Định mức NVL (BOM) | Bill of Materials | Danh sách và số lượng NVL cần để làm ra 1 đơn vị sản phẩm | Manufacturing → Products → Bills of Materials |
| BOM nhiều cấp | Multi-level BOM | BOM có thành phần là bán thành phẩm, mà bán thành phẩm đó lại có BOM riêng | BOM lồng nhau |
| Lệnh sản xuất | Manufacturing Order (MO) | Lệnh yêu cầu sản xuất một số lượng sản phẩm theo BOM | Manufacturing → Operations → Manufacturing Orders |
| Công đoạn | Operation | Một bước trong quy trình sản xuất, ví dụ Cắt, Lắp ráp, Sơn | Tab Operations trong BOM |
| Quy trình công nghệ | Routing | Chuỗi các công đoạn có thứ tự để làm ra sản phẩm | Các Operations của BOM |
| Phiếu công việc | Work Order (WO) | Phần việc của một công đoạn trong một MO cụ thể | Manufacturing → Operations → Work Orders |
| Trung tâm sản xuất | Work Center | Nơi thực hiện công đoạn (máy, chuyền, tổ) | Manufacturing → Configuration → Work Centers |
| Sản xuất theo đơn | Make-to-Order (MTO) | Chỉ sản xuất khi có đơn bán | Route "Replenish on Order (MTO)" và "Manufacture" |
| Sản xuất để tồn kho | Make-to-Stock (MTS) | Sản xuất trước theo dự báo, bán từ tồn kho | Mặc định |
| Quy tắc tồn tối thiểu | Reordering rule (Min/Max) | Khi tồn xuống dưới mức Min, hệ thống đề xuất mua hoặc sản xuất để bù lên mức Max | Inventory → Operations → Replenishment |
| Thời gian chờ hàng | Lead time | Thời gian từ khi đặt mua hoặc ra lệnh đến khi có hàng | Tab Purchase / Inventory của Product |
| Yêu cầu báo giá | Request for Quotation (RFQ) | Đơn mua ở dạng nháp gửi nhà cung cấp | Purchase → Orders → RFQs |
| Đơn mua | Purchase Order (PO) | RFQ đã được xác nhận | Purchase → Orders → Purchase Orders |
| Phiếu nhập kho | Receipt | Phiếu nhận hàng vào kho | Inventory → Operations → Receipts |
| Phiếu giao hàng | Delivery Order | Phiếu xuất kho giao cho khách | Inventory → Operations → Deliveries |
| Xuất NVL cho sản xuất | Component consumption / Pick Components | Lấy NVL khỏi kho để đưa vào sản xuất | Trên MO (1 bước) hoặc phiếu Pick Components (nhiều bước) |
| Hủy hàng | Scrap | Loại bỏ NVL hoặc sản phẩm hỏng khỏi tồn kho | Nút Scrap trên MO |
| Làm lại | Rework | Sửa sản phẩm lỗi để đạt chuẩn | Ghi trong module MES |
| Tồn thực tế | On Hand | Số lượng đang có trong kho | Cột On Hand |
| Tồn dự báo | Forecasted | Tồn thực tế cộng hàng sắp nhập trừ hàng sắp xuất | Cột Forecasted |
| Đơn vị tính | Unit of Measure (UoM) | Cái, tấm, kg, lít, m² | Inventory → Configuration → UoM |
| Ca sản xuất | Shift | Ca 1: 06:00–14:00, Ca 2: 14:00–22:00 | Module MES |
| Sản lượng đạt / lỗi | Good / Defect quantity | Số sản phẩm đạt chuẩn / không đạt chuẩn trong ca | Module MES |
| Tỷ lệ lỗi | Defect rate | Số lỗi ÷ (số đạt + số lỗi) × 100% | Module MES (trường tính toán) |
| Thời gian dừng máy | Downtime | Số phút dây chuyền không sản xuất được (thiếu vật tư, hỏng máy…) | Module MES |
| OEE | Overall Equipment Effectiveness | Hiệu suất thiết bị tổng thể = Khả dụng × Hiệu suất × Chất lượng (chỉ nhắc đến, ngoài phạm vi) | — |

## 2. Thuật ngữ phân tích nghiệp vụ và triển khai

| Thuật ngữ | Tiếng Anh | Giải thích |
|---|---|---|
| As-Is / To-Be | Current / Future state | Quy trình hiện tại / quy trình mong muốn sau khi có hệ thống |
| BPMN | Business Process Model and Notation | Ký hiệu chuẩn để vẽ sơ đồ quy trình, có swimlane theo bộ phận |
| Fit-Gap | Fit-Gap Analysis | So sánh yêu cầu với tính năng có sẵn: Có sẵn (Fit), Cấu hình (Config), Phát triển thêm (Gap) |
| URD | User Requirements Document | Tài liệu yêu cầu của người dùng, viết theo ngôn ngữ nghiệp vụ |
| FRD | Functional Requirements Document | Tài liệu đặc tả chức năng hệ thống: luồng, màn hình, dữ liệu, quy tắc |
| MoSCoW | Must / Should / Could / Won't | Phương pháp xếp mức ưu tiên yêu cầu |
| Business rule | Quy tắc nghiệp vụ | Điều kiện hoặc ràng buộc hệ thống phải tuân theo |
| Dữ liệu gốc | Master data | Dữ liệu dùng chung, ít thay đổi: sản phẩm, BOM, nhà cung cấp, khách hàng |
| Chuyển dữ liệu | Data migration | Đưa dữ liệu từ hệ thống cũ (Excel) vào hệ thống mới |
| UAT | User Acceptance Testing | Người dùng kiểm thử để chấp nhận hệ thống trước khi đưa vào sử dụng |
| Test case | Kịch bản kiểm thử | Bước thực hiện, dữ liệu, kết quả mong đợi, kết quả thực tế |
| Ma trận truy vết | Traceability Matrix | Bảng liên kết yêu cầu → chức năng → test case |
| Key user | Người dùng chủ chốt | Đại diện bộ phận, tham gia xác nhận yêu cầu và UAT |
| Go-live | Đưa vào vận hành | Thời điểm chính thức dùng hệ thống mới |
| Sign-off | Phê duyệt | Xác nhận đồng ý tài liệu hoặc kết quả |

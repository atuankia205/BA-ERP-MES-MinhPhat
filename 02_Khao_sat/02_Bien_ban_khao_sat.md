# BIÊN BẢN KHẢO SÁT YÊU CẦU
### Dự án MP-ERP-01 – Công ty CP Nội thất Minh Phát (giả định)

| Thông tin | Nội dung |
|---|---|
| Người thực hiện | Nguyễn Anh Tuấn – BA |
| Thời gian | 26/11/2026 (mô phỏng 5 buổi phỏng vấn, mỗi buổi 30–45 phút) |
| Hình thức | Phỏng vấn trực tiếp tại xưởng và văn phòng |
| Phiên bản | 1.0 |

> [!NOTE]
> Toàn bộ câu trả lời dưới đây là **giả định**, được xây dựng dựa trên đặc điểm các xưởng nội thất vừa và nhỏ. Mỗi câu hỏi gắn với mã vấn đề (P01–P08) và mã **phát hiện (F-xx)** sẽ chuyển thành yêu cầu trong URD ở D4.

## Cách dùng bộ câu hỏi
Hỏi từ **tổng quan đến chi tiết**, ưu tiên câu hỏi mở ("Anh/chị mô tả…", "Lần gần nhất… xảy ra thế nào?"), sau đó hỏi con số để định lượng. Cuối mỗi buổi, nhắc lại để người được phỏng vấn xác nhận.

---

## Buổi 1 – Quản đốc xưởng (SH02, Bà Nguyễn Thị Lan)

| # | Câu hỏi | Câu trả lời (giả định) | Liên quan |
|---|---|---|---|
| 1 | Chị mô tả quy trình từ lúc có đơn đến lúc giao hàng? | Kinh doanh gửi đơn qua Zalo → kế hoạch lập lệnh → kho xuất NVL → 3 tổ làm → QC → nhập kho → giao. Thường mất 7–10 ngày với đơn vài chục sản phẩm. | – |
| 2 | Khó khăn lớn nhất của xưởng hiện nay là gì? | Thiếu vật tư giữa chừng và không biết lỗi do khâu nào. Có tuần phải dừng cả tổ lắp ráp nửa ngày. | P02, P06 |
| 3 | Chị theo dõi tiến độ một đơn hàng bằng cách nào? | Đi xuống từng tổ hỏi, hoặc đọc nhóm Zalo. Giám đốc hỏi thì tôi không trả lời ngay được. | P05 |
| 4 | Định mức NVL cho các sản phẩm hiện lưu ở đâu? Ai duyệt? | Nằm trong file Excel của anh Hải, tôi duyệt. Thực tế công nhân hay dùng dư vì cắt sai hoặc ván lỗi. | P03 |
| 5 | Chị muốn xem những số liệu gì mỗi ngày/tuần? | Sản lượng từng tổ, số lỗi và nguyên nhân, đơn nào trễ. Mỗi tuần họp xưởng một lần. | P06, P07 |
| 6 | Nếu có hệ thống mới, điều gì khiến chị lo lắng nhất? | Công nhân không quen máy tính, làm chậm sản xuất. Nhập liệu phải thật đơn giản. | Rủi ro |

**Phát hiện:**
- **F01:** Định mức NVL cần được chuẩn hóa (BOM) và Quản đốc là người duyệt; cho phép sửa nhưng phải kiểm soát.
- **F02:** Quản đốc cần xem tiến độ đơn hàng theo công đoạn mà không phải đi hỏi.
- **F03:** Cần báo cáo sản lượng và lỗi theo tổ/công đoạn theo ngày, tuần.

---

## Buổi 2 – Nhân viên Kế hoạch sản xuất (SH03, Anh Phạm Đức Hải)

| # | Câu hỏi | Câu trả lời (giả định) | Liên quan |
|---|---|---|---|
| 7 | Anh mô tả các bước lập một lệnh sản xuất? | Nhận đơn, mở Excel nhân số lượng với định mức từng loại NVL, so với tồn kho trên file, rồi in lệnh. | P04 |
| 8 | Mất bao lâu, và sai sót thường ở đâu? | Khoảng 2 giờ mỗi ngày. Hay sai khi sản phẩm có nhiều phụ kiện hoặc khi đơn thay đổi giữa chừng mà tôi quên cập nhật. | P04 |
| 9 | Tồn kho trong file lấy từ đâu? | Từ file kho chị Hà gửi, thường là số của hôm trước. Nên nhiều khi tôi tưởng còn mà thực tế đã hết. | P01, P02 |
| 10 | Khi khách đổi số lượng hoặc hủy đơn thì làm sao? | Sửa Excel, in lại lệnh, báo miệng cho tổ trưởng. Có lần tổ vẫn làm theo lệnh cũ. | P04, P05 |
| 11 | Anh muốn hệ thống tự làm gì cho anh? | Tự tính NVL từ đơn, báo thiếu NVL ngay, và thấy lệnh đang ở công đoạn nào. | – |

**Phát hiện:**
- **F04:** Lệnh sản xuất phải tự sinh từ đơn bán, tự tính nhu cầu NVL theo BOM.
- **F05:** Hệ thống phải cho biết ngay đủ hay thiếu NVL khi xác nhận lệnh.
- **F06:** Khi đơn thay đổi hoặc hủy, lệnh sản xuất liên quan phải được cập nhật và các bên thấy được.

---

## Buổi 3 – Thủ kho (SH04, Chị Lê Thu Hà) và Nhân viên Mua hàng (SH07, Anh Hoàng Minh Đức)

| # | Câu hỏi | Câu trả lời (giả định) | Liên quan |
|---|---|---|---|
| 12 | Chị mô tả cách xuất NVL cho sản xuất? | Tổ trưởng cầm lệnh in xuống, tôi viết phiếu xuất tay, 2 bên ký. Cuối ngày tôi nhập vào Excel. | P01 |
| 13 | Khi kiểm kê, chênh lệch hay phát sinh ở đâu? | Do quên ghi phiếu hoặc ghi sai số. Mỗi quý kiểm kê chênh khoảng 8%. | P01 |
| 14 | Có trường hợp tổ trưởng xin NVL thêm ngoài định mức không? | Có, thường xuyên. Tôi cứ xuất, ghi chú chung chung "xin thêm". Không ai tổng hợp lại. | P03 |
| 15 | Nhận hàng từ nhà cung cấp thì kiểm tra thế nào? | Đối chiếu phiếu giao hàng với thực tế rồi ghi sổ, sau đó mới nhập Excel. | – |
| 16 | (Mua hàng) Anh biết cần mua gì khi nào bằng cách nào? | Thủ kho nhắn khi sắp hết, hoặc tổ trưởng báo hết. Ván MDF thường phải mua gấp, giao trong 1–2 ngày, giá cao hơn khoảng 5–8%. | P02 |
| 17 | (Mua hàng) Thời gian giao hàng các NVL chính? | Ván MDF 3–5 ngày, khung sắt 7 ngày, sơn 2 ngày, ốc vít 1 ngày. | P02 |
| 18 | (Mua hàng) Anh có định mức tồn tối thiểu nào không? | Không có con số cố định, tôi ước lượng theo kinh nghiệm. | P02 |

**Phát hiện:**
- **F07:** Xuất NVL phải theo BOM của lệnh sản xuất; xuất thêm ngoài định mức phải ghi lý do và có cảnh báo.
- **F08:** Tồn kho phải cập nhật ngay khi xuất, nhập; không nhập lại cuối ngày.
- **F09:** Cần quy tắc tồn tối thiểu (Min/Max) theo NVL và thời gian giao hàng của nhà cung cấp để tự đề xuất mua.
- **F10:** Nhận hàng phải đối chiếu với đơn mua.

---

## Buổi 4 – Tổ trưởng sản xuất (SH05, Anh Đỗ Văn Tùng) và nhân viên QC (SH06, Chị Vũ Thị Mai)

| # | Câu hỏi | Câu trả lời (giả định) | Liên quan |
|---|---|---|---|
| 19 | Anh nhận việc và báo sản lượng như thế nào? | Nhận lệnh giấy từ kế hoạch. Cuối ca tôi đếm số sản phẩm xong rồi nhắn Zalo cho Quản đốc, khoảng 10 phút. | P07 |
| 20 | Trong ca có những sự cố nào làm dừng sản xuất? | Hết vật tư, máy cắt hỏng, chờ sơn khô. Tôi không ghi lại, nhớ đại khái. | P08 |
| 21 | Anh có dùng được máy tính hoặc điện thoại không? | Điện thoại thì dùng quen. Máy tính chỉ dùng được ít. Nhập trên điện thoại hoặc màn hình nhập thật gọn thì làm được. | Rủi ro |
| 22 | Một tổ thường làm ở một ca hay nhiều ca? | Mỗi ca một tổ trưởng; mỗi công đoạn có người phụ trách riêng. Sản phẩm dở dang qua ca sau thì bàn giao miệng. | P07 |
| 23 | (QC) Chị kiểm tra những gì, ở công đoạn nào? | Chỉ kiểm cuối chuyền: kích thước, bề mặt sơn, độ chắc. Lỗi ghi vào sổ: ngày, mã sản phẩm, loại lỗi. | P06 |
| 24 | (QC) Các loại lỗi phổ biến? | Nứt gỗ, sai kích thước, lỗi sơn (chảy, bong), thiếu phụ kiện. Lỗi sơn nhiều nhất nhưng tôi chưa thống kê. | P06 |
| 25 | (QC) Sản phẩm lỗi xử lý thế nào? | Nhẹ thì làm lại, nặng thì hủy. Không ghi rõ là lỗi do khâu nào. | P06 |

**Phát hiện:**
- **F11:** Tổ trưởng ghi **sản lượng đạt/lỗi theo ca và công đoạn** trên màn hình đơn giản (dùng được trên điện thoại hoặc máy tính bảng), dưới 1 phút mỗi lần.
- **F12:** Cần ghi **lý do lỗi** theo danh mục chuẩn (nứt gỗ, sai kích thước, lỗi sơn, thiếu phụ kiện, khác) và **thời gian dừng máy**.
- **F13:** Ghi nhận phải gắn với lệnh sản xuất và công đoạn để truy ngược lỗi.
- **F14:** Cần xử lý sản phẩm lỗi theo hai hướng: làm lại hoặc hủy.
- **F15:** Công nhân không có tài khoản hệ thống; chỉ tổ trưởng nhập liệu.

---

## Buổi 5 – Giám đốc (SH01, Ông Trần Văn Minh), Kinh doanh (SH08), Kế toán trưởng (SH09)

| # | Câu hỏi | Câu trả lời (giả định) | Liên quan |
|---|---|---|---|
| 26 | Anh muốn xem thông tin gì từ xưởng, và bao lâu một lần? | Mỗi sáng muốn biết hôm qua xưởng làm được bao nhiêu, đơn nào có nguy cơ trễ. Mỗi tuần xem tỷ lệ lỗi. | P05, P07 |
| 27 | Mục tiêu của anh khi đầu tư hệ thống này? | Giảm thất thoát vật tư và trả lời khách chính xác về tiến độ. Chi phí phần mềm phải thấp, nên chọn nền tảng mã nguồn mở. | MT1–MT4 |
| 28 | (Kinh doanh) Khách thường hỏi gì về tiến độ? | "Đơn của tôi đến đâu rồi?" Tôi phải gọi cho kế hoạch hoặc Quản đốc, mất 10–15 phút. | P05 |
| 29 | (Kế toán) Hiện hóa đơn xuất như thế nào? | Dựa phiếu giao hàng, xuất trên MISA. Không muốn đổi MISA vì đã dùng nhiều năm. | Phạm vi |
| 30 | (Kế toán) Cần gì từ hệ thống mới? | Phiếu giao hàng đúng số lượng thực xuất để đối chiếu hóa đơn. Tạm không cần tích hợp MISA. | Phạm vi |

**Phát hiện:**
- **F16:** Giám đốc cần báo cáo hằng ngày về sản lượng và đơn có nguy cơ trễ.
- **F17:** Nhân viên kinh doanh phải tra cứu được trạng thái đơn trong hệ thống, không phải gọi hỏi.
- **F18:** Phiếu giao hàng phải đúng số lượng thực xuất. **Tích hợp MISA nằm ngoài phạm vi.**

---

## Tổng hợp phát hiện và liên kết sang URD

| Mã | Phát hiện | Vai trò | Giải pháp dự kiến | Loại (dự đoán Fit-Gap) |
|---|---|---|---|---|
| F01 | Chuẩn hóa BOM, Quản đốc duyệt | Quản đốc | Odoo MRP: BOM | Fit/Config |
| F02 | Xem tiến độ đơn theo công đoạn | Quản đốc, Kinh doanh | Work Orders, trạng thái MO | Fit |
| F03 | Báo cáo sản lượng, lỗi theo tổ/công đoạn | Quản đốc, Giám đốc | Module MES, báo cáo | **Gap** |
| F04 | Lệnh sản xuất tự sinh từ đơn bán | Kế hoạch | Route MTO + Manufacture | Config |
| F05 | Báo thiếu/đủ NVL khi xác nhận lệnh | Kế hoạch | Check availability | Fit |
| F06 | Cập nhật lệnh khi đơn đổi hoặc hủy | Kế hoạch | Odoo (hủy/sửa SO, MO) | Fit/Config |
| F07 | Xuất NVL theo BOM, cảnh báo vượt định mức | Thủ kho | Flexible Consumption = Allowed with warning | Config |
| F08 | Tồn kho cập nhật ngay | Thủ kho | Inventory | Fit |
| F09 | Min/Max và lead time để tự đề xuất mua | Mua hàng | Reordering rule + Vendor lead time | Config |
| F10 | Nhận hàng đối chiếu đơn mua | Thủ kho | Receipt từ PO | Fit |
| F11 | Ghi sản lượng đạt/lỗi theo ca, công đoạn, giao diện gọn | Tổ trưởng | Module MES | **Gap** |
| F12 | Lý do lỗi chuẩn và thời gian dừng máy | Tổ trưởng, QC | Module MES | **Gap** |
| F13 | Gắn ghi nhận với MO và công đoạn | Tổ trưởng | Module MES | **Gap** |
| F14 | Xử lý lỗi: làm lại hoặc hủy | QC | Scrap (Odoo) + ghi nhận ở MES | Config/**Gap** |
| F15 | Công nhân không có tài khoản, chỉ tổ trưởng nhập | Tổ trưởng | Phân quyền | Config |
| F16 | Báo cáo hằng ngày, đơn có nguy cơ trễ | Giám đốc | Báo cáo MES; MO theo ngày dự kiến | Gap/Config |
| F17 | Kinh doanh tra trạng thái đơn | Kinh doanh | SO → MO (Source), trạng thái | Fit |
| F18 | Phiếu giao đúng số lượng thực xuất; ngoài phạm vi MISA | Kế toán | Delivery Order | Fit |

> Các mục có F = Gap đã được kiểm chứng ở D1 (xem mục 4, 5, 10 của nhật ký khám phá).

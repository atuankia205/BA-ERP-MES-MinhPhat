# TÀI LIỆU YÊU CẦU NGƯỜI DÙNG (URD)
### Dự án MP-ERP-01 – Công ty CP Nội thất Minh Phát (giả định)

| Thông tin | Nội dung |
|---|---|
| Phiên bản | 1.2 (đã chốt OQ-01 đến OQ-06 và đồng bộ rà soát D5) |
| Ngày | 30/11/2026 |
| Người soạn | Nguyễn Anh Tuấn – BA |
| Người phê duyệt (giả định) | Bà Nguyễn Thị Lan – Quản đốc xưởng |
| Tài liệu liên quan | Project Brief, Biên bản khảo sát (F01–F18), To-Be (BR01–BR10), Fit-Gap (R01–R23), FRD phần 1 (FN-01–FN-09), FRD phần 2 (FN-10–FN-15) |

> [!NOTE]
> Tên người, số liệu đều là **giả định**. Mọi yêu cầu truy được về phát hiện khảo sát (F-xx) và dòng Fit-Gap (R-xx).

## 1. Mục đích và phạm vi

Tài liệu mô tả yêu cầu của người dùng đối với hệ thống Odoo 18 và module `mes_production_log` để số hóa quy trình *Đơn bán → Lệnh sản xuất → Xuất NVL → Sản xuất → Kiểm tra chất lượng → Giao hàng* của xưởng. Phạm vi như Project Brief mục 4. Tài liệu viết theo ngôn ngữ nghiệp vụ; cách hệ thống thực hiện sẽ nằm ở FRD.

**Quy ước:** Mã `URD-xx`; ưu tiên MoSCoW (Must = bắt buộc cho go-live, Should = nên có, Could = có thể có, Won't = không làm); cột *Loại* theo Fit-Gap (Fit, Config, Gap).

## 2. Tổng hợp

| Mức ưu tiên | Số yêu cầu |
|---|---|
| Must | 18 |
| Should | 11 |
| Could | 1 |
| **Tổng** | **30** |

| Vai trò | Số yêu cầu |
|---|---|
| Kinh doanh | 4 |
| Kế hoạch | 4 |
| Quản đốc | 8 |
| Thủ kho | 5 |
| Mua hàng | 2 |
| Tổ trưởng | 5 |
| QC | 4 |
| Giám đốc | 3 |
| IT | 1 |
| Kế toán | 1 |

## 3. Yêu cầu theo nhóm

### A. Đơn hàng và theo dõi tiến độ

| Mã | Vai trò | Yêu cầu | MoSCoW | Loại | Fit-Gap | F | BR |
|---|---|---|---|---|---|---|---|
| URD-01 | Kinh doanh | **Xác nhận đơn tự sinh lệnh sản xuất.** Là nhân viên Kinh doanh, tôi muốn khi xác nhận đơn bán của 3 sản phẩm chính thì hệ thống tự tạo lệnh sản xuất (MO) có tham chiếu đơn bán, để không phải báo lại cho Kế hoạch. | Must | Config | R03 | F04, F17 | BR01 |
| URD-02 | Kinh doanh, Quản đốc | **Xem trạng thái đơn và tiến độ công đoạn.** Là nhân viên Kinh doanh hoặc Quản đốc, tôi muốn xem đơn hàng đang ở trạng thái nào và công đoạn nào, để trả lời khách ngay mà không phải gọi xuống xưởng. | Should | Fit | R11 | F02, F17 | – |
| URD-03 | Kế hoạch, Kinh doanh | **Xử lý khi khách đổi số lượng hoặc hủy đơn.** Là nhân viên Kế hoạch, tôi muốn có quy trình rõ ràng khi khách giảm số lượng hoặc hủy đơn, để MO không bị bỏ sót và gây sản xuất thừa. | Should | Gap (xử lý bằng quy trình, không code) | R06 | F06 | – |

### B. Kế hoạch sản xuất và dữ liệu gốc

| Mã | Vai trò | Yêu cầu | MoSCoW | Loại | Fit-Gap | F | BR |
|---|---|---|---|---|---|---|---|
| URD-04 | Kế hoạch | **Tự tính nhu cầu NVL theo định mức.** Là nhân viên Kế hoạch, tôi muốn lệnh sản xuất tự tính nhu cầu NVL theo số lượng và định mức BOM, để không phải tính tay bằng Excel. | Must | Fit | R04 | F04 | BR01 |
| URD-05 | Kế hoạch | **Biết ngay đủ hay thiếu NVL.** Là nhân viên Kế hoạch, tôi muốn khi xác nhận MO hệ thống cho biết ngay đủ hay thiếu NVL, để quyết định mua hoặc dời lịch. | Must | Fit | R05 | F05 | – |
| URD-06 | Quản đốc | **Định mức NVL (BOM) chuẩn, 2 cấp.** Là Quản đốc, tôi muốn định mức NVL của 3 sản phẩm được khai báo chuẩn trên hệ thống (gồm bán thành phẩm mặt bàn), do tôi duyệt, để mọi người dùng chung một định mức. | Must | Config | R01 | F01 | BR01 |
| URD-07 | Quản đốc | **Công đoạn và trung tâm sản xuất.** Là Quản đốc, tôi muốn khai báo 4 trung tâm sản xuất (Cắt–Pha phôi, Lắp ráp, Sơn–Hoàn thiện, QC) và thứ tự công đoạn của từng sản phẩm, để theo dõi tiến độ theo công đoạn. | Must | Config | R02 | F02 | – |

### C. Kho

| Mã | Vai trò | Yêu cầu | MoSCoW | Loại | Fit-Gap | F | BR |
|---|---|---|---|---|---|---|---|
| URD-08 | Thủ kho | **Xuất NVL theo lệnh sản xuất.** Là Thủ kho, tôi muốn xuất NVL ngay trên hệ thống theo lệnh sản xuất, để không phải viết phiếu tay và nhập lại cuối ngày. | Must | Fit | R07 | F07, F08 | BR02 |
| URD-09 | Thủ kho, Quản đốc | **Cảnh báo khi tiêu hao vượt định mức.** Là Thủ kho, tôi muốn hệ thống cảnh báo khi số lượng NVL tiêu hao vượt định mức, để phát hiện hao hụt sớm. | Should | Config | R08 | F07 | BR03 |
| URD-10 | Thủ kho | **Nhận hàng đối chiếu đơn mua.** Là Thủ kho, tôi muốn nhận hàng từ nhà cung cấp theo đơn mua, để đối chiếu số lượng thực nhận với đơn. | Must | Fit | R09 | F10 | – |
| URD-11 | Thủ kho | **Xem tồn kho thực tế và dự báo.** Là Thủ kho, tôi muốn xem tồn thực tế (On Hand) và tồn dự báo (Forecasted) của NVL và thành phẩm, để biết kịp thời sắp hết hàng. | Must | Fit | R07 | F08 | – |
| URD-12 | Thủ kho, Kinh doanh | **Nhập thành phẩm và giao hàng đúng số thực xuất.** Là Thủ kho, tôi muốn khi hoàn tất MO thì thành phẩm được nhập kho, và phiếu giao hàng ghi đúng số lượng thực xuất, để kế toán đối chiếu hóa đơn. | Must | Fit | R12 | F18 | – |

### D. Mua hàng

| Mã | Vai trò | Yêu cầu | MoSCoW | Loại | Fit-Gap | F | BR |
|---|---|---|---|---|---|---|---|
| URD-13 | Mua hàng | **Tự đề xuất mua khi dưới mức tối thiểu.** Là nhân viên Mua hàng, tôi muốn hệ thống tự đề xuất mua NVL khi tồn xuống dưới mức tối thiểu, có tính thời gian giao hàng của nhà cung cấp, để không phải mua gấp. | Must | Config | R10 | F09 | BR04 |
| URD-14 | Mua hàng | **Xác nhận đơn mua và theo dõi nhận hàng.** Là nhân viên Mua hàng, tôi muốn xác nhận RFQ thành đơn mua và theo dõi đã nhận hàng hay chưa, để làm việc với nhà cung cấp. | Should | Fit | R09 | F10 | – |

### E. Tổ trưởng: nhật ký sản xuất (MES)

| Mã | Vai trò | Yêu cầu | MoSCoW | Loại | Fit-Gap | F | BR |
|---|---|---|---|---|---|---|---|
| URD-15 | Tổ trưởng | **Ghi nhật ký sản xuất theo ca và công đoạn.** Là Tổ trưởng, tôi muốn cuối ca (hoặc nhiều lần trong ca) ghi lại sản lượng đạt và số lượng lỗi sơ bộ theo MO, công đoạn và ca, để không phải nhắn Zalo. | Must | Gap | R14 | F11, F13 | BR05, BR08 |
| URD-16 | Tổ trưởng | **Xem lũy kế và cảnh báo khi vượt số lượng MO.** Là Tổ trưởng, tôi muốn thấy ngay số lũy kế đã ghi so với số lượng kế hoạch của MO, và được nhắc khi tổng vượt số lượng MO, để tránh nhập trùng nhưng vẫn làm bù được hàng lỗi. | Must | Gap | R14 | F11 | BR07 |
| URD-17 | Tổ trưởng | **Ghi thời gian dừng máy và lý do.** Là Tổ trưởng, tôi muốn ghi số phút dừng và lý do dừng theo ca và công đoạn, để Quản đốc biết nguyên nhân mất năng suất. | Should | Gap | R16 | F12 | – |
| URD-18 | Tổ trưởng, Quản đốc | **Chốt nhật ký cuối ca.** Là Tổ trưởng, tôi muốn chốt nhật ký ở trạng thái Đã xác nhận cuối ca, và Quản đốc rà soát được, để số liệu có chủ và không bị sửa tùy tiện. | Should | Gap | R14 | F11 | BR05 |
| URD-19 | Tổ trưởng | **Nhập nhanh trên điện thoại hoặc máy tính bảng.** Là Tổ trưởng, tôi muốn màn hình nhập nhật ký gọn, có giá trị mặc định, dùng được trên điện thoại hoặc máy tính bảng, để nhập dưới 1 phút. | Should | Config | R21 | F11 | – |

### F. QC: phiếu kiểm lỗi

| Mã | Vai trò | Yêu cầu | MoSCoW | Loại | Fit-Gap | F | BR |
|---|---|---|---|---|---|---|---|
| URD-20 | QC | **Ghi phiếu kiểm lỗi theo công đoạn.** Là nhân viên QC, tôi muốn ghi phiếu kiểm theo MO và công đoạn gồm số lượng kiểm, số đạt, số lỗi, lý do lỗi, và hướng xử lý (làm lại hoặc hủy), để có số liệu lỗi chính thức. | Must | Gap | R15, R17 | F12, F13, F14 | BR10 |
| URD-21 | QC | **Bắt buộc lý do lỗi theo danh mục chuẩn.** Là nhân viên QC, tôi muốn chọn lý do lỗi từ danh mục chuẩn (nứt gỗ, sai kích thước, lỗi sơn, thiếu phụ kiện, khác), để thống kê được. | Must | Gap | R15 | F12 | BR06 |
| URD-22 | QC | **Hủy sản phẩm lỗi đồng bộ với tồn kho.** Là nhân viên QC, tôi muốn khi sản phẩm lỗi cần hủy thì liên kết được với chức năng Scrap của Odoo, để tồn kho giảm đúng. | Should | Config + Gap | R17 | F14 | – |
| URD-23 | Quản đốc, QC | **Đối chiếu số liệu lỗi giữa Tổ trưởng và QC.** Là Quản đốc, tôi muốn xem chênh lệch giữa số lỗi sơ bộ Tổ trưởng ghi và số lỗi QC ghi cho cùng MO, ngày, ca (và tổng hợp theo MO), để phát hiện bất thường. | Should | Gap | R19 | F03 | BR10 |

### G. Báo cáo cho quản lý

| Mã | Vai trò | Yêu cầu | MoSCoW | Loại | Fit-Gap | F | BR |
|---|---|---|---|---|---|---|---|
| URD-24 | Quản đốc, Giám đốc | **Báo cáo tỷ lệ lỗi chính thức.** Là Quản đốc hoặc Giám đốc, tôi muốn xem tỷ lệ lỗi theo công đoạn, theo ca, theo tuần, lấy từ phiếu kiểm của QC, để biết khâu nào gây lỗi nhiều nhất. | Must | Gap | R19 | F03, F16 | BR10 |
| URD-25 | Quản đốc, Giám đốc | **Báo cáo sản lượng theo ngày, ca, công đoạn.** Là Quản đốc hoặc Giám đốc, tôi muốn xem sản lượng đạt theo ngày, ca, công đoạn ngay khi hết ca, để không phải chờ tổng hợp hôm sau. | Must | Gap | R19, R20 | F03, F16 | – |
| URD-26 | Giám đốc | **Danh sách lệnh sản xuất trễ hạn.** Là Giám đốc, tôi muốn xem danh sách MO đã quá ngày dự kiến mà chưa xong, để can thiệp sớm với đơn có nguy cơ trễ. | Should | Config | R20 | F16 | – |

### H. Chung và triển khai

| Mã | Vai trò | Yêu cầu | MoSCoW | Loại | Fit-Gap | F | BR |
|---|---|---|---|---|---|---|---|
| URD-27 | Quản trị hệ thống | **Phân quyền theo vai trò.** Là Quản đốc, tôi muốn phân quyền theo vai trò: Tổ trưởng chỉ sửa nhật ký của mình, QC chỉ tạo và sửa phiếu kiểm, Giám đốc chỉ xem; công nhân không có tài khoản, để dữ liệu có chủ rõ ràng. | Must | Config | R18 | F15 | BR08 |
| URD-28 | Kế hoạch, Kho, BA | **Nhập dữ liệu gốc từ Excel.** Là nhân viên Kế hoạch hoặc Thủ kho, tôi muốn nhập sản phẩm, NVL, BOM, nhà cung cấp, tồn đầu kỳ từ file Excel mẫu, để không phải gõ lại từng dòng. | Must | Fit | R22 | – | – |
| URD-29 | IT | **Sao lưu và khôi phục dữ liệu.** Là nhân viên IT, tôi muốn có quy trình sao lưu và khôi phục cơ sở dữ liệu, để dữ liệu không bị mất. | Should | Config | R23 | – | – |
| URD-30 | Kế toán | **Hóa đơn bán và mua ở mức minh họa.** Là Kế toán, tôi muốn xem hóa đơn bán và hóa đơn mua sinh từ đơn hàng ở mức minh họa luồng, để đối chiếu; không tích hợp với MISA. | Could | Fit | R13 | F18 | BR09 |

## 4. Tiêu chí chấp nhận

Mỗi tiêu chí là một kịch bản kiểm thử ở mức nghiệp vụ; sẽ được triển khai thành test case UAT ở D9.

**URD-01 – Xác nhận đơn tự sinh lệnh sản xuất** (Must)
- AC1: Cho đơn bán 10 bàn BLV-120 ở trạng thái báo giá, Khi bấm Confirm, Thì hệ thống tạo MO số lượng 10 và trường Source ghi mã đơn bán.
- AC2: Cho sản phẩm không thuộc 3 sản phẩm MTO, Khi xác nhận đơn, Thì hệ thống không tự tạo MO.

**URD-02 – Xem trạng thái đơn và tiến độ công đoạn** (Should)
- AC1: Cho một đơn bán đã có MO đang chạy, Khi mở đơn bán, Thì thấy được MO liên quan và trạng thái của MO.
- AC2: Cho MO có work order, Khi mở MO, Thì thấy work order nào đang chạy hoặc đã xong.

**URD-03 – Xử lý khi khách đổi số lượng hoặc hủy đơn** (Should)
- AC1: Cho đơn bán có MO, Khi tăng số lượng, Thì hệ thống tự tạo thêm MO cho phần tăng thêm.
- AC2: Cho đơn bán có một hoặc nhiều MO, Khi giảm số lượng hoặc hủy đơn, Thì Kinh doanh báo Kế hoạch và Kế hoạch rà cảnh báo Next Activity (khi giảm SL) hoặc danh sách đơn Cancelled (khi hủy đơn), lọc toàn bộ MO theo Source = mã đơn bán để cập nhật hoặc hủy thủ công, ghi lý do vào chatter và bấm Mark Done đóng cảnh báo Exception (theo SOP tại FN-02).
- AC3: Cho quy trình xử lý này, Khi chạy UAT, Thì có test case riêng và kết quả đạt.

**URD-04 – Tự tính nhu cầu NVL theo định mức** (Must)
- AC1: Cho MO 10 bàn BLV-120 và BOM đã khai báo, Khi xác nhận MO, Thì danh sách NVL và số lượng cần (To Consume) bằng 10 nhân định mức từng NVL.

**URD-05 – Biết ngay đủ hay thiếu NVL** (Must)
- AC1: Cho tồn kho đủ NVL, Khi xác nhận MO, Thì MO ở trạng thái Ready.
- AC2: Cho tồn kho thiếu NVL, Khi xác nhận MO, Thì MO ở trạng thái Waiting và hiển thị NVL còn thiếu.

**URD-06 – Định mức NVL (BOM) chuẩn, 2 cấp** (Must)
- AC1: Cho 3 sản phẩm BLV-120, GVP-01, THS-02, Khi mở BOM, Thì thấy danh sách NVL, số lượng và công đoạn tương ứng.
- AC2: Cho BLV-120, Khi xem cấu trúc BOM, Thì thấy bán thành phẩm 'Mặt bàn' là thành phần có BOM riêng.
- AC3: Cho việc sửa BOM, Khi người dùng không thuộc nhóm Quản đốc hoặc Kế hoạch, Thì không sửa được.

**URD-07 – Công đoạn và trung tâm sản xuất** (Must)
- AC1: Cho MO của BLV-120, Khi xác nhận MO, Thì sinh ra các work order theo đúng thứ tự Cắt, Lắp ráp, Sơn.

**URD-08 – Xuất NVL theo lệnh sản xuất** (Must)
- AC1: Cho MO ở trạng thái Ready (quy trình kho 1 bước tại FN-04), Khi giữ chỗ và hoàn tất MO, Thì tồn dự báo (Forecasted) giảm ngay khi giữ chỗ và tồn thực tế (On Hand) giảm đúng số lượng Consumed ngay khi Mark as Done MO.
- AC2: Cho việc xuất NVL, Khi thực hiện, Thì phải thông qua MO, không có thao tác xuất tự do ngoài lệnh.

**URD-09 – Cảnh báo khi tiêu hao vượt định mức** (Should)
- AC1: Cho BOM đặt Flexible Consumption là 'Allowed with warning', Khi sửa số lượng tiêu hao lớn hơn định mức, Thì hiện hộp thoại cảnh báo.
- AC2: Cho BOM chứa NVL giá trị cao đặt Flexible Consumption là 'Blocked' (thuộc tính cấp BOM trong Odoo), Khi tiêu hao vượt định mức, Thì hệ thống không cho xác nhận.

**URD-10 – Nhận hàng đối chiếu đơn mua** (Must)
- AC1: Cho đơn mua đã xác nhận, Khi nhận hàng và Validate, Thì tồn kho NVL tăng đúng số lượng thực nhận và đơn mua cập nhật số lượng đã nhận.

**URD-11 – Xem tồn kho thực tế và dự báo** (Must)
- AC1: Cho một NVL có đơn mua đang chờ nhận, Khi mở sản phẩm, Thì On Hand và Forecasted hiển thị khác nhau, đúng theo đơn mua.

**URD-12 – Nhập thành phẩm và giao hàng đúng số thực xuất** (Must)
- AC1: Cho MO hoàn tất, Khi bấm Mark as Done, Thì tồn thành phẩm tăng đúng số lượng.
- AC2: Cho phiếu giao hàng, Khi Validate, Thì tồn thành phẩm giảm đúng số lượng giao.

**URD-13 – Tự đề xuất mua khi dưới mức tối thiểu** (Must)
- AC1: Cho NVL có Min 20, Max 100, tồn dự báo còn 5, Khi chạy Replenishment, Thì hệ thống tạo RFQ cho nhà cung cấp mặc định với số lượng bù lên mức Max.
- AC2: Cho NVL mua ngoài, Khi kiểm tra dữ liệu gốc, Thì mỗi NVL đều có nhà cung cấp, thời gian giao hàng và quy tắc Min/Max.

**URD-14 – Xác nhận đơn mua và theo dõi nhận hàng** (Should)
- AC1: Cho RFQ tự sinh, Khi bấm Confirm Order, Thì RFQ thành đơn mua và sinh phiếu nhập kho.

**URD-15 – Ghi nhật ký sản xuất theo ca và công đoạn** (Must)
- AC1: Cho MO đang sản xuất, Khi Tổ trưởng tạo nhật ký, Thì chọn được MO, công đoạn, ca, và nhập SL đạt, SL lỗi sơ bộ.
- AC2: Cho một ca, một công đoạn, một MO, Khi nhập nhiều dòng nhật ký, Thì hệ thống lưu từng dòng và báo cáo cộng dồn các dòng.
- AC3: Cho nhật ký, Khi lưu, Thì ghi lại người nhập và thời điểm nhập.

**URD-16 – Xem lũy kế và cảnh báo khi vượt số lượng MO** (Must)
- AC1: Cho MO số lượng 100 và đã ghi tổng 90, Khi mở nhật ký mới, Thì hiển thị 'Đã ghi 90 / 100'.
- AC2: Cho tổng sau khi lưu vượt 100, Khi lưu, Thì hiện cảnh báo, bắt buộc nhập ghi chú lý do (ví dụ làm bù hàng lỗi), và vẫn cho lưu.
- AC3: Cho giá trị âm hoặc tổng vượt 150% số lượng MO (ngưỡng 150% đã chốt ở OQ-01, cấu hình dạng tham số), Khi lưu, Thì hệ thống chặn.

**URD-17 – Ghi thời gian dừng máy và lý do** (Should)
- AC1: Cho nhật ký ca, Khi nhập số phút dừng lớn hơn 0, Thì bắt buộc chọn lý do dừng trong 5 mục chuẩn (thiếu vật tư, máy hỏng, chờ sơn khô, mất điện, khác; chọn 'khác' thì bắt buộc nhập ghi chú, theo OQ-04).
- AC2: Cho số phút dừng, Khi nhập số âm, Thì hệ thống báo lỗi.

**URD-18 – Chốt nhật ký cuối ca** (Should)
- AC1: Cho nhật ký ở trạng thái Nháp, Khi Tổ trưởng xác nhận, Thì chuyển sang Đã xác nhận và không sửa được nữa.
- AC2: Cho nhật ký đã xác nhận, Khi cần sửa, Thì chỉ Quản đốc mở lại được, kèm ghi lý do vào chatter; Kế hoạch chỉ xem (theo OQ-03).

**URD-19 – Nhập nhanh trên điện thoại hoặc máy tính bảng** (Should)
- AC1: Cho màn hình nhập, Khi mở, Thì ngày, ca, người nhập đã được điền sẵn.
- AC2: Cho 3 Tổ trưởng thử nhập, Khi đo thời gian, Thì trung bình dưới 1 phút mỗi lần.

**URD-20 – Ghi phiếu kiểm lỗi theo công đoạn** (Must)
- AC1: Cho MO đang sản xuất, Khi QC tạo phiếu kiểm, Thì chọn được MO, công đoạn, ca và nhập SL kiểm, SL đạt, SL lỗi.
- AC1b: Cho phiếu kiểm cuối chuyền chưa xác định được khâu gây lỗi, Khi tạo phiếu, Thì công đoạn mặc định là 'QC cuối chuyền'; nếu xác định được khâu gây lỗi thì chọn công đoạn tương ứng (theo OQ-05).
- AC2: Cho SL đạt cộng SL lỗi, Khi lưu, Thì phải bằng SL kiểm.

**URD-21 – Bắt buộc lý do lỗi theo danh mục chuẩn** (Must)
- AC1: Cho SL lỗi lớn hơn 0, Khi để trống lý do, Thì hệ thống báo lỗi và không cho lưu.
- AC2: Cho SL lỗi bằng 0, Khi lưu, Thì không bắt buộc lý do.

**URD-22 – Hủy sản phẩm lỗi đồng bộ với tồn kho** (Should)
- AC1: Cho phiếu kiểm có hướng xử lý 'Hủy', Khi thực hiện Scrap trên MO, Thì tồn kho giảm đúng số lượng hủy và số lượng hủy khớp với phiếu kiểm.

**URD-23 – Đối chiếu số liệu lỗi giữa Tổ trưởng và QC** (Should)
- AC1: Cho một MO có cả nhật ký và phiếu kiểm, Khi mở báo cáo đối chiếu, Thì hiển thị hai số cạnh nhau và chênh lệch.
- AC2: Cho chênh lệch vượt ngưỡng 5% (tính theo |SL lỗi Tổ trưởng − SL lỗi QC| / SL kiểm QC > 5%; bỏ qua nếu SL kiểm QC bằng 0, theo OQ-02), Khi xem báo cáo, Thì dòng đó được đánh dấu.

**URD-24 – Báo cáo tỷ lệ lỗi chính thức** (Must)
- AC1: Cho dữ liệu phiếu kiểm của nhiều công đoạn và nhiều ngày, Khi mở báo cáo, Thì nhóm được theo công đoạn, ca, tuần.
- AC2: Cho tỷ lệ lỗi, Khi tính, Thì bằng SL lỗi chia SL kiểm của phiếu QC, không cộng lỗi sơ bộ của Tổ trưởng.
- AC3: Cho báo cáo, Khi lọc theo công đoạn có tỷ lệ lỗi trên 5%, Thì chỉ hiển thị các dòng thỏa điều kiện.

**URD-25 – Báo cáo sản lượng theo ngày, ca, công đoạn** (Must)
- AC1: Cho các nhật ký đã xác nhận trong ngày, Khi mở báo cáo, Thì thấy tổng sản lượng đạt nhóm theo ca và công đoạn.
- AC2: Cho báo cáo, Khi hết ca và nhật ký đã xác nhận, Thì số liệu có ngay, không qua bước tổng hợp thủ công.

**URD-26 – Danh sách lệnh sản xuất trễ hạn** (Should)
- AC1: Cho MO có ngày dự kiến đã qua và chưa hoàn tất, Khi áp dụng bộ lọc Late, Thì MO đó xuất hiện trong danh sách.

**URD-27 – Phân quyền theo vai trò** (Must)
- AC1: Cho Tổ trưởng A, Khi mở nhật ký do Tổ trưởng B tạo, Thì không sửa được.
- AC2: Cho Giám đốc, Khi mở nhật ký hoặc phiếu kiểm, Thì chỉ xem, không có nút Lưu hoặc Xóa.

**URD-28 – Nhập dữ liệu gốc từ Excel** (Must)
- AC1: Cho file Excel mẫu đã điền, Khi import, Thì số bản ghi trên hệ thống bằng số dòng dữ liệu hợp lệ trong file.
- AC2: Cho dòng sai định dạng, Khi import, Thì hệ thống báo rõ dòng nào sai.

**URD-29 – Sao lưu và khôi phục dữ liệu** (Should)
- AC1: Cho quy trình sao lưu, Khi chạy, Thì tạo ra file backup, và khôi phục được lên một database mới với dữ liệu giống bản gốc.

**URD-30 – Hóa đơn bán và mua ở mức minh họa** (Could)
- AC1: Cho đơn bán đã giao, Khi tạo hóa đơn, Thì số lượng và đơn giá khớp đơn bán.

## 5. Yêu cầu phi chức năng

| Mã | Nhóm | Yêu cầu | MoSCoW |
|---|---|---|---|
| NFR-01 | Khả dụng | Màn hình nhập nhật ký và phiếu kiểm hiển thị tốt trên điện thoại và máy tính bảng; thời gian nhập một lần dưới 1 phút. | Should |
| NFR-02 | Ngôn ngữ | Giao diện, danh mục lý do lỗi và thông báo lỗi bằng tiếng Việt. | Must |
| NFR-03 | Truy vết | Mọi bản ghi nhật ký, phiếu kiểm lưu người tạo và thời điểm tạo; thay đổi trạng thái được ghi lại. | Should |
| NFR-04 | Hiệu năng | Báo cáo mở trong vòng 5 giây với dữ liệu một năm (giả định khoảng 20.000 dòng). | Should |
| NFR-05 | Sao lưu | Sao lưu cơ sở dữ liệu ít nhất mỗi ngày một lần. | Should |

## 6. Ngoài phạm vi (Won't)

- Tích hợp MISA (xuất dữ liệu hóa đơn, kế toán)
- Tính giá thành sản phẩm, kế toán chi phí
- Kết nối máy móc, IoT, thu thập dữ liệu tự động
- Lập kế hoạch năng lực chi tiết (APS)
- Quản lý lô hoặc số serial
- Lương, chấm công, bảo trì máy móc

## 7. Giả định

1. Mỗi MO thuộc một đơn bán (MTO) và chỉ thuộc 3 sản phẩm chính.
2. Mỗi công nhân không có tài khoản; chỉ Tổ trưởng và QC dùng hệ thống để nhập.
3. Xưởng có điện thoại hoặc máy tính bảng tại khu vực mỗi tổ và khu vực QC.
4. Odoo 18 Community, không dùng app Quality hay Shop Floor của bản Enterprise.
5. Tỷ lệ lỗi chính thức của hệ thống lấy từ phiếu kiểm QC; số lỗi Tổ trưởng ghi chỉ là số sơ bộ để đối chiếu.

## 8. Câu hỏi mở và quyết định (giả định)

| Mã | Câu hỏi | Liên quan | Quyết định | Trạng thái |
|---|---|---|---|---|
| OQ-01 | Ngưỡng chặn cứng khi tổng (đạt + lỗi) vượt số lượng MO | URD-16 | Chặn khi tổng vượt 150% số lượng MO hoặc giá trị âm; để ở dạng tham số chỉnh được sau go-live | Đã chốt (giả định) |
| OQ-02 | Ngưỡng chênh lệch lỗi giữa Tổ trưởng và QC cần đánh dấu | URD-23 | Đánh dấu khi \|SL lỗi Tổ trưởng − SL lỗi QC\| / SL kiểm QC > 5%; nếu SL kiểm QC bằng 0 thì bỏ qua để tránh chia cho 0 | Đã chốt (giả định) |
| OQ-03 | Ai được mở lại nhật ký đã xác nhận | URD-18 | Chỉ Quản đốc, kèm ghi lý do vào chatter; Kế hoạch chỉ xem | Đã chốt (giả định) |
| OQ-04 | Danh mục lý do dừng máy | URD-17 | 5 lý do: Thiếu vật tư, Máy hỏng, Chờ sơn khô, Mất điện, Khác (chọn Khác bắt buộc ghi chú) | Đã chốt (giả định) |
| OQ-05 | Phiếu kiểm gắn công đoạn nào khi QC chỉ kiểm cuối chuyền | URD-20 | Mặc định 'QC cuối chuyền' (thuộc trung tâm QC); nếu xác định rõ khâu gây lỗi thì chọn công đoạn đó để phục vụ URD-24 | Đã chốt (giả định) |
| OQ-06 | Có cần cảnh báo rõ hơn khi khách giảm số lượng đơn | URD-03 | Không phát triển ở giai đoạn 1; dùng Next Activity mặc định kết hợp SOP phối hợp Kinh doanh–Kế hoạch tại FN-02; xem xét ở giai đoạn 2 | Đã chốt (giả định) |

## 9. Quyết định đã chốt từ D3

| Mã | Quyết định | Lý do |
|---|---|---|
| BR05 | Cho phép nhiều dòng nhật ký trong cùng ca, công đoạn, MO; báo cáo cộng dồn; có trạng thái Nháp và Đã xác nhận | Phù hợp thực tế nhiều mẻ trong ca, giữ lịch sử từng lần ghi |
| BR07 | Cảnh báo mềm khi tổng vượt số lượng MO, bắt buộc ghi lý do; chặn cứng giá trị âm hoặc vượt ngưỡng lớn | Cần làm bù hàng lỗi để đủ số lượng giao |
| BR10 | Tách phiếu kiểm lỗi QC khỏi nhật ký Tổ trưởng; tỷ lệ lỗi chính thức lấy từ QC | Tách trách nhiệm, tránh cộng trùng, mở rộng được trường của QC |

## 10. Phê duyệt

| Vai trò | Họ tên | Chữ ký, ngày |
|---|---|---|
| Quản đốc (Process Owner) | Bà Nguyễn Thị Lan | |
| Giám đốc (Sponsor) | Ông Trần Văn Minh | |
| BA | Nguyễn Anh Tuấn | |
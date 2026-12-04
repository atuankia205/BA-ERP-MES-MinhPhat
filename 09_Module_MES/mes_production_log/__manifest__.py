{
    'name': 'Quản lý Sản xuất Xưởng (MES) – Minh Phát',
    'version': '18.0.1.0.0',
    'summary': 'Nhật ký sản xuất theo ca, phiếu kiểm lỗi QC, đồng bộ Scrap và báo cáo đối chiếu cho Xưởng Nội thất Minh Phát',
    'description': """
Module MES bổ sung cho Odoo 18 Community (Dự án MP-ERP-01 – Công ty CP Nội thất Minh Phát):
- FN-10: Nhật ký sản xuất theo ca (mes.production.log) – SL đạt, lỗi sơ bộ, lũy kế MO, ngưỡng 150%, dừng máy 5 lý do, chốt cuối ca.
- FN-11: Phiếu kiểm lỗi QC (mes.qc.inspection) – Nguồn tỷ lệ lỗi chính thức, đồng bộ tạo phiếu hủy stock.scrap.
- FN-12: Báo cáo sản lượng, tỷ lệ lỗi chính thức (QC) và SQL View đối chiếu lỗi Tổ trưởng – QC (mes.defect.comparison).
- FN-13: Phân quyền 4 nhóm (Xem báo cáo, Tổ trưởng, Nhân viên QC, Quản đốc) và kiểm soát sửa/xóa phiếu đã xác nhận.
    """,
    'author': 'Nguyễn Anh Tuấn – 2023603507',
    'category': 'Manufacturing',
    'depends': ['base', 'mail', 'mrp', 'stock'],
    'data': [
        'security/mes_security.xml',
        'security/ir.model.access.csv',
        'data/ir_sequence_data.xml',
        'data/ir_config_parameter_data.xml',
        'wizard/mes_reopen_wizard_views.xml',
        'views/mes_production_log_views.xml',
        'views/mes_qc_inspection_views.xml',
        'views/mes_defect_comparison_views.xml',
        'views/mes_menus.xml',
    ],
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
}

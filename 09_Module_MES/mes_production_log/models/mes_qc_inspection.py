from markupsafe import Markup
from odoo import api, fields, models
from odoo.exceptions import UserError, ValidationError
from .mes_production_log import SHIFT_SELECTION


DEFECT_REASON_SELECTION = [
    ('nut_go', 'Nứt gỗ'),
    ('sai_kt', 'Sai kích thước'),
    ('loi_son', 'Lỗi sơn'),
    ('thieu_pk', 'Thiếu phụ kiện'),
    ('khac', 'Khác'),
]

DISPOSITION_SELECTION = [
    ('none', 'Không có lỗi'),
    ('rework', 'Làm lại'),
    ('scrap', 'Hủy (Scrap)'),
]


class MesQcInspection(models.Model):
    _name = 'mes.qc.inspection'
    _description = 'Phiếu kiểm lỗi QC'
    _inherit = ['mail.thread']
    _order = 'date desc, id desc'

    @api.model
    def _default_date_vn(self):
        return fields.Date.context_today(self.with_context(tz='Asia/Ho_Chi_Minh'))

    @api.model
    def _default_shift_vn(self):
        local_dt = fields.Datetime.context_timestamp(
            self.with_context(tz='Asia/Ho_Chi_Minh'),
            fields.Datetime.now(),
        )
        return 'ca1' if local_dt.hour < 14 else 'ca2'

    @api.model
    def _default_workcenter_qc(self):
        wc = self.env['mrp.workcenter'].search([('code', '=', 'WC-QC')], limit=1)
        return wc.id if wc else False

    name = fields.Char(
        string='Mã phiếu QC',
        required=True,
        copy=False,
        readonly=True,
        default='Mới',
    )
    date = fields.Date(
        string='Ngày kiểm tra',
        required=True,
        default=_default_date_vn,
        tracking=True,
        help='Quy ước D10: nhập đúng Ngày sản xuất của lô hàng nếu kiểm vắt sang ca sau.',
    )
    shift = fields.Selection(
        selection=SHIFT_SELECTION,
        string='Ca làm việc',
        required=True,
        default=_default_shift_vn,
        tracking=True,
    )
    production_id = fields.Many2one(
        comodel_name='mrp.production',
        string='Lệnh sản xuất (MO)',
        required=True,
        domain="[('state', 'in', ('confirmed', 'progress', 'to_close', 'done'))]",
        tracking=True,
    )
    product_id = fields.Many2one(
        comodel_name='product.product',
        string='Sản phẩm',
        related='production_id.product_id',
        store=True,
        readonly=True,
    )
    workcenter_id = fields.Many2one(
        comodel_name='mrp.workcenter',
        string='Công đoạn (nguồn lỗi / QC)',
        required=True,
        default=_default_workcenter_qc,
        tracking=True,
        help='Mặc định là QC cuối chuyền (OQ-05); nếu xác định rõ khâu gây lỗi thì chọn công đoạn tương ứng.',
    )
    inspector_id = fields.Many2one(
        comodel_name='res.users',
        string='Nhân viên QC',
        required=True,
        default=lambda self: self.env.user,
        tracking=True,
    )
    qty_checked = fields.Integer(
        string='SL kiểm tra',
        required=True,
        default=1,
        tracking=True,
    )
    qty_pass = fields.Integer(
        string='SL đạt',
        required=True,
        default=1,
        tracking=True,
    )
    qty_defect = fields.Integer(
        string='SL lỗi chính thức',
        required=True,
        default=0,
        tracking=True,
    )
    defect_rate = fields.Float(
        string='Tỷ lệ lỗi (%)',
        compute='_compute_defect_rate',
        store=True,
        digits=(6, 2),
        help='Tỷ lệ lỗi từng phiếu = SL lỗi / SL kiểm × 100. Trên Pivot tổng hợp chỉ cộng SUM(SL kiểm) và SUM(SL lỗi).',
    )
    defect_reason = fields.Selection(
        selection=DEFECT_REASON_SELECTION,
        string='Lý do lỗi',
        tracking=True,
    )
    disposition = fields.Selection(
        selection=DISPOSITION_SELECTION,
        string='Hướng xử lý',
        required=True,
        default='none',
        tracking=True,
    )
    scrap_id = fields.Many2one(
        comodel_name='stock.scrap',
        string='Phiếu hủy kho (Scrap)',
        readonly=True,
        copy=False,
        tracking=True,
    )
    scrap_state = fields.Selection(
        related='scrap_id.state',
        string='Trạng thái phiếu hủy',
        readonly=True,
        store=False,
    )
    state = fields.Selection(
        selection=[
            ('draft', 'Nháp'),
            ('confirmed', 'Đã xác nhận'),
        ],
        string='Trạng thái',
        required=True,
        default='draft',
        tracking=True,
    )
    note = fields.Text(string='Ghi chú / Mô tả lỗi')

    _sql_constraints = [
        ('name_unique', 'unique(name)', 'Mã phiếu kiểm lỗi QC đã tồn tại!'),
    ]

    @api.depends('qty_checked', 'qty_defect')
    def _compute_defect_rate(self):
        for rec in self:
            if rec.qty_checked and rec.qty_checked > 0:
                rec.defect_rate = (rec.qty_defect / rec.qty_checked) * 100.0
            else:
                rec.defect_rate = 0.0

    @api.onchange('qty_checked', 'qty_defect')
    def _onchange_quantities(self):
        checked = self.qty_checked or 0
        defect = self.qty_defect or 0
        self.qty_pass = max(0, checked - defect)
        if defect == 0:
            self.disposition = 'none'
            self.defect_reason = False
        elif self.disposition == 'none':
            self.disposition = 'rework'

    @api.constrains(
        'date', 'qty_checked', 'qty_pass', 'qty_defect',
        'defect_reason', 'disposition', 'note',
    )
    def _check_business_rules(self):
        today_vn = self._default_date_vn()
        for rec in self:
            if rec.date and rec.date > today_vn:
                raise ValidationError('Ngày kiểm tra không được lớn hơn ngày hiện tại.')
            if rec.qty_checked <= 0:
                raise ValidationError('SL kiểm tra phải lớn hơn 0.')
            if rec.qty_pass < 0 or rec.qty_defect < 0:
                raise ValidationError('SL đạt và SL lỗi chính thức không được nhỏ hơn 0.')
            if (rec.qty_pass + rec.qty_defect) != rec.qty_checked:
                raise ValidationError('SL đạt + SL lỗi phải bằng SL kiểm tra.')

            if rec.qty_defect > 0:
                if not rec.defect_reason:
                    raise ValidationError('Vui lòng chọn Lý do lỗi khi SL lỗi lớn hơn 0.')
                if rec.disposition not in ('rework', 'scrap'):
                    raise ValidationError(
                        'Khi SL lỗi lớn hơn 0, Hướng xử lý bắt buộc là Làm lại hoặc Hủy (Scrap).'
                    )
                if rec.defect_reason == 'khac' and not (rec.note or '').strip():
                    raise ValidationError('Vui lòng nhập Ghi chú / Mô tả lỗi khi chọn lý do là Khác.')
            else:
                if rec.disposition != 'none':
                    raise ValidationError('Khi SL lỗi bằng 0, Hướng xử lý phải là Không có lỗi.')

    @api.model_create_multi
    def create(self, vals_list):
        seq = self.env['ir.sequence']
        for vals in vals_list:
            if vals.get('name', 'Mới') == 'Mới':
                vals['name'] = seq.next_by_code('mes.qc.inspection') or 'Mới'
        return super().create(vals_list)

    def write(self, vals):
        allowed_internal_keys = {'message_follower_ids', 'message_main_attachment_id', 'scrap_id'}
        if not self.env.context.get('mes_allow_state_change'):
            non_allowed = set(vals.keys()) - allowed_internal_keys
            if non_allowed and any(rec.state == 'confirmed' for rec in self):
                raise UserError(
                    'Phiếu kiểm lỗi QC đã xác nhận không thể chỉnh sửa. '
                    'Vui lòng liên hệ Quản đốc để mở lại phiếu.'
                )
        return super().write(vals)

    def unlink(self):
        if any(rec.state == 'confirmed' for rec in self):
            raise UserError('Không được xóa phiếu kiểm lỗi QC đã xác nhận.')
        return super().unlink()

    def action_confirm(self):
        for rec in self:
            if rec.state != 'draft':
                continue
            rec.with_context(mes_allow_state_change=True).write({'state': 'confirmed'})
        return True

    def action_create_scrap(self):
        self.ensure_one()
        if self.state != 'confirmed':
            raise UserError('Vui lòng xác nhận phiếu QC trước khi tạo phiếu hủy kho (Scrap).')
        if self.disposition != 'scrap' or self.qty_defect <= 0:
            raise UserError('Chỉ tạo phiếu hủy kho khi Hướng xử lý là Hủy (Scrap) và SL lỗi > 0.')
        if self.scrap_id:
            return self.action_view_scrap()

        company = self.production_id.company_id or self.env.company
        scrap_location = self.env['stock.location'].search([
            ('scrap_location', '=', True),
            ('company_id', 'in', [company.id, False]),
        ], limit=1)
        if not scrap_location:
            raise UserError('Không tìm thấy vị trí phế phẩm (Virtual Locations/Scrap) đang hoạt động.')

        scrap_vals = {
            'product_id': self.product_id.id,
            'product_uom_id': self.product_id.uom_id.id,
            'scrap_qty': self.qty_defect,
            'production_id': self.production_id.id,
            'location_id': self.production_id.location_dest_id.id,
            'scrap_location_id': scrap_location.id,
            'origin': self.name,
            'company_id': company.id,
        }
        scrap = self.env['stock.scrap'].create(scrap_vals)
        self.with_context(mes_allow_state_change=True).write({'scrap_id': scrap.id})
        self.message_post(
            body=Markup(
                'Đã tạo phiếu hủy kho (Scrap) nháp: <b>%s</b> (SL: %s %s). '
                'Vui lòng kiểm tra vị trí tồn kho và bấm Validate trên phiếu hủy.'
            ) % (scrap.name, self.qty_defect, self.product_id.uom_id.name)
        )
        return self.action_view_scrap()

    def action_view_scrap(self):
        self.ensure_one()
        if not self.scrap_id:
            return False
        return {
            'name': 'Phiếu hủy kho (Scrap)',
            'type': 'ir.actions.act_window',
            'res_model': 'stock.scrap',
            'res_id': self.scrap_id.id,
            'view_mode': 'form',
            'target': 'current',
        }

    def action_open_reopen_wizard(self):
        self.ensure_one()
        if not self.env.user.has_group('mes_production_log.group_mes_manager'):
            raise UserError('Chỉ Quản đốc xưởng mới có quyền mở lại phiếu QC đã xác nhận.')
        if self.scrap_state == 'done':
            raise UserError(
                'Không thể mở lại phiếu QC vì phiếu hủy kho (Scrap) liên kết đã hoàn tất (Done). '
                'Việc mở lại có thể gây lệch tồn kho.'
            )
        return {
            'name': 'Mở lại Phiếu kiểm lỗi QC',
            'type': 'ir.actions.act_window',
            'res_model': 'mes.log.reopen.wizard',
            'view_mode': 'form',
            'target': 'new',
            'context': {
                'default_model_name': self._name,
                'default_res_id': self.id,
            },
        }

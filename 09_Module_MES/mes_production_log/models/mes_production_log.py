from odoo import api, fields, models
from odoo.exceptions import UserError, ValidationError


SHIFT_SELECTION = [
    ('ca1', 'Ca 1 (06:00–14:00)'),
    ('ca2', 'Ca 2 (14:00–22:00)'),
]

DOWNTIME_REASON_SELECTION = [
    ('thieu_vt', 'Thiếu vật tư'),
    ('may_hong', 'Máy hỏng'),
    ('cho_son', 'Chờ sơn khô'),
    ('mat_dien', 'Mất điện'),
    ('khac', 'Khác'),
]


class MesProductionLog(models.Model):
    _name = 'mes.production.log'
    _description = 'Nhật ký sản xuất theo ca'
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

    name = fields.Char(
        string='Mã nhật ký',
        required=True,
        copy=False,
        readonly=True,
        default='Mới',
    )
    date = fields.Date(
        string='Ngày sản xuất',
        required=True,
        default=_default_date_vn,
        tracking=True,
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
        domain="[('state', 'in', ('confirmed', 'progress', 'to_close'))]",
        tracking=True,
    )
    product_id = fields.Many2one(
        comodel_name='product.product',
        string='Sản phẩm',
        related='production_id.product_id',
        store=True,
        readonly=True,
    )
    mo_qty = fields.Float(
        string='SL kế hoạch MO',
        related='production_id.product_qty',
        readonly=True,
    )
    workcenter_id = fields.Many2one(
        comodel_name='mrp.workcenter',
        string='Công đoạn (Work Center)',
        required=True,
        domain="[('code', '!=', 'WC-QC')]",
        tracking=True,
    )
    leader_id = fields.Many2one(
        comodel_name='res.users',
        string='Tổ trưởng ghi nhận',
        required=True,
        default=lambda self: self.env.user,
        tracking=True,
    )
    qty_good = fields.Integer(
        string='SL đạt',
        required=True,
        default=0,
        tracking=True,
    )
    qty_defect_prelim = fields.Integer(
        string='SL lỗi sơ bộ',
        required=True,
        default=0,
        help='Số lỗi sơ bộ do Tổ trưởng ghi để đối chiếu; không dùng để tính tỷ lệ lỗi chính thức (BR10).',
        tracking=True,
    )
    qty_logged_before = fields.Integer(
        string='Đã ghi trước đó',
        compute='_compute_cumulative',
    )
    qty_total_cumulative = fields.Integer(
        string='Lũy kế sau phiếu này',
        compute='_compute_cumulative',
    )
    cumulative_display = fields.Char(
        string='Tiến độ ghi nhận',
        compute='_compute_cumulative',
    )
    is_over_mo = fields.Boolean(
        string='Vượt SL kế hoạch MO',
        compute='_compute_is_over_mo',
        store=True,
    )
    over_mo_reason = fields.Text(
        string='Lý do vượt SL MO',
        help='Bắt buộc nhập khi tổng lũy kế vượt SL kế hoạch MO (ví dụ: Làm bù hàng lỗi).',
    )
    downtime_min = fields.Integer(
        string='Thời gian dừng máy (phút)',
        default=0,
    )
    downtime_reason = fields.Selection(
        selection=DOWNTIME_REASON_SELECTION,
        string='Lý do dừng máy',
    )
    downtime_note = fields.Text(
        string='Ghi chú dừng máy',
        help='Bắt buộc mô tả cụ thể khi chọn lý do dừng máy là Khác (OQ-04).',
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
    note = fields.Text(string='Ghi chú chung')

    _sql_constraints = [
        ('name_unique', 'unique(name)', 'Mã nhật ký sản xuất đã tồn tại!'),
    ]

    @api.depends('production_id', 'workcenter_id', 'qty_good', 'qty_defect_prelim', 'mo_qty')
    def _compute_cumulative(self):
        LogSudo = self.env['mes.production.log'].sudo()
        for rec in self:
            if not rec.production_id or not rec.workcenter_id:
                rec.qty_logged_before = 0
                rec.qty_total_cumulative = (rec.qty_good or 0) + (rec.qty_defect_prelim or 0)
                rec.cumulative_display = ''
                continue

            domain = [
                ('production_id', '=', rec.production_id.id),
                ('workcenter_id', '=', rec.workcenter_id.id),
            ]
            # Exclude current record using _origin.id to avoid NewId errors during form editing
            if rec._origin.id:
                domain.append(('id', '!=', rec._origin.id))
            other_logs = LogSudo.search(domain)
            logged_before = sum((l.qty_good or 0) + (l.qty_defect_prelim or 0) for l in other_logs)
            total_cum = logged_before + (rec.qty_good or 0) + (rec.qty_defect_prelim or 0)

            rec.qty_logged_before = logged_before
            rec.qty_total_cumulative = total_cum
            rec.cumulative_display = f'Đã ghi {logged_before} / {int(rec.mo_qty or 0)}'

    @api.depends('production_id', 'workcenter_id', 'qty_good', 'qty_defect_prelim', 'mo_qty', 'state', 'over_mo_reason')
    def _compute_is_over_mo(self):
        for rec in self:
            # Không tự bật cờ vượt SL trên phiếu cũ đã confirmed khi có phiếu mới tạo sau
            if rec.state == 'confirmed':
                rec.is_over_mo = bool(rec.over_mo_reason)
                continue
            rec.is_over_mo = bool(rec.mo_qty and rec.qty_total_cumulative > rec.mo_qty)

    @api.onchange('downtime_min')
    def _onchange_downtime_min(self):
        if (self.downtime_min or 0) <= 0:
            self.downtime_reason = False
            self.downtime_note = False

    @api.onchange('downtime_reason')
    def _onchange_downtime_reason(self):
        if self.downtime_reason != 'khac':
            self.downtime_note = False

    def _get_max_over_ratio(self):
        param_val = self.env['ir.config_parameter'].sudo().get_param(
            'mes_production_log.max_over_ratio', default='1.5'
        )
        try:
            ratio = float(param_val)
            return ratio if ratio > 0 else 1.5
        except (TypeError, ValueError):
            return 1.5

    @api.constrains(
        'date', 'production_id', 'workcenter_id',
        'qty_good', 'qty_defect_prelim', 'over_mo_reason',
        'downtime_min', 'downtime_reason', 'downtime_note',
    )
    def _check_business_rules(self):
        if self.env.context.get('mes_skip_constraints'):
            return
        today_vn = self._default_date_vn()
        max_ratio = self._get_max_over_ratio()
        for rec in self:
            if rec.date and rec.date > today_vn:
                raise ValidationError('Ngày sản xuất không được lớn hơn ngày hiện tại.')
            if rec.qty_good < 0 or rec.qty_defect_prelim < 0:
                raise ValidationError('SL đạt và SL lỗi sơ bộ không được nhỏ hơn 0.')
            if rec.downtime_min < 0:
                raise ValidationError('Thời gian dừng máy không được nhỏ hơn 0.')
            if (rec.qty_good + rec.qty_defect_prelim) == 0 and rec.downtime_min == 0:
                raise ValidationError(
                    'Phiếu rỗng: vui lòng nhập ít nhất SL đạt, SL lỗi sơ bộ hoặc thời gian dừng máy lớn hơn 0.'
                )

            # Recompute cumulative reliably against DB
            if rec.production_id and rec.workcenter_id and rec.mo_qty > 0:
                domain = [
                    ('production_id', '=', rec.production_id.id),
                    ('workcenter_id', '=', rec.workcenter_id.id),
                    ('id', '!=', rec.id),
                ]
                other_logs = self.env['mes.production.log'].sudo().search(domain)
                logged_before = sum((l.qty_good or 0) + (l.qty_defect_prelim or 0) for l in other_logs)
                total_cum = logged_before + rec.qty_good + rec.qty_defect_prelim
                max_allowed = rec.mo_qty * max_ratio
                if total_cum > max_allowed:
                    raise ValidationError(
                        f'Tổng lũy kế ({total_cum}) vượt quá {int(max_ratio * 100)}% '
                        f'SL kế hoạch MO ({int(rec.mo_qty)}). Vui lòng kiểm tra lại số liệu nhập.'
                    )
                if total_cum > rec.mo_qty and not (rec.over_mo_reason or '').strip():
                    raise ValidationError(
                        f'Tổng lũy kế ({total_cum}) vượt SL kế hoạch MO ({int(rec.mo_qty)}). '
                        'Vui lòng nhập Lý do vượt SL MO trước khi lưu.'
                    )

            if rec.downtime_min > 0:
                if not rec.downtime_reason:
                    raise ValidationError('Vui lòng chọn Lý do dừng máy khi Thời gian dừng máy lớn hơn 0.')
                if rec.downtime_reason == 'khac' and not (rec.downtime_note or '').strip():
                    raise ValidationError('Vui lòng nhập Ghi chú dừng máy khi chọn lý do là Khác.')

    @api.model_create_multi
    def create(self, vals_list):
        seq = self.env['ir.sequence']
        for vals in vals_list:
            if vals.get('name', 'Mới') == 'Mới':
                vals['name'] = seq.next_by_code('mes.production.log') or 'Mới'
        return super().create(vals_list)

    def write(self, vals):
        allowed_chatter_keys = {'message_follower_ids', 'message_main_attachment_id', 'is_over_mo'}
        if not self.env.context.get('mes_allow_state_change'):
            non_chatter = set(vals.keys()) - allowed_chatter_keys
            if non_chatter and any(rec.state == 'confirmed' for rec in self):
                raise UserError(
                    'Nhật ký sản xuất đã xác nhận không thể chỉnh sửa. '
                    'Vui lòng liên hệ Quản đốc để mở lại phiếu.'
                )
        return super().write(vals)

    def unlink(self):
        if any(rec.state == 'confirmed' for rec in self):
            raise UserError('Không được xóa nhật ký sản xuất đã xác nhận.')
        return super().unlink()

    def action_confirm(self):
        for rec in self:
            if rec.state != 'draft':
                continue
            rec.with_context(mes_allow_state_change=True).write({'state': 'confirmed'})
        return True

    def action_open_reopen_wizard(self):
        self.ensure_one()
        if not self.env.user.has_group('mes_production_log.group_mes_manager'):
            raise UserError('Chỉ Quản đốc xưởng mới có quyền mở lại phiếu đã xác nhận.')
        return {
            'name': 'Mở lại Nhật ký sản xuất',
            'type': 'ir.actions.act_window',
            'res_model': 'mes.log.reopen.wizard',
            'view_mode': 'form',
            'target': 'new',
            'context': {
                'default_model_name': self._name,
                'default_res_id': self.id,
            },
        }

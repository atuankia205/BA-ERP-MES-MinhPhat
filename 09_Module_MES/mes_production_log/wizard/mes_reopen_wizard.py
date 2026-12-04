from markupsafe import Markup
from odoo import fields, models
from odoo.exceptions import UserError


class MesLogReopenWizard(models.TransientModel):
    _name = 'mes.log.reopen.wizard'
    _description = 'Mở lại phiếu MES đã xác nhận'

    model_name = fields.Char(string='Model', required=True, readonly=True)
    res_id = fields.Integer(string='Record ID', required=True, readonly=True)
    reason = fields.Text(
        string='Lý do mở lại',
        required=True,
        help='Bắt buộc nhập lý do; nội dung sẽ được tự động ghi vào Chatter (OQ-03).',
    )

    def action_confirm_reopen(self):
        self.ensure_one()
        if not self.env.user.has_group('mes_production_log.group_mes_manager'):
            raise UserError('Chỉ Quản đốc xưởng mới có quyền mở lại phiếu đã xác nhận.')
        if not (self.reason or '').strip():
            raise UserError('Vui lòng nhập Lý do mở lại phiếu.')
        if self.model_name not in ('mes.production.log', 'mes.qc.inspection'):
            raise UserError('Loại phiếu không hợp lệ.')

        record = self.env[self.model_name].browse(self.res_id)
        if not record.exists():
            raise UserError('Không tìm thấy bản ghi cần mở lại.')
        if self.model_name == 'mes.qc.inspection' and record.scrap_state == 'done':
            raise UserError(
                'Không thể mở lại phiếu QC vì phiếu hủy kho (Scrap) liên kết đã hoàn tất (Done).'
            )

        record.with_context(
            mes_allow_state_change=True,
            mes_skip_constraints=True,
        ).write({'state': 'draft'})
        record.message_post(
            body=Markup(
                '<b>Quản đốc (%s) đã mở lại phiếu về Nháp.</b><br/>Lý do: %s'
            ) % (self.env.user.name, self.reason.strip())
        )
        return {'type': 'ir.actions.act_window_close'}

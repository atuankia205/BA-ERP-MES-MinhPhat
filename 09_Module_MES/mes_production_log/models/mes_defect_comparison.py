from odoo import fields, models, tools
from .mes_production_log import SHIFT_SELECTION


class MesDefectComparison(models.Model):
    _name = 'mes.defect.comparison'
    _description = 'Đối chiếu lỗi Tổ trưởng và QC'
    _auto = False
    _order = 'date desc, production_id desc, shift'

    production_id = fields.Many2one(
        comodel_name='mrp.production',
        string='Lệnh sản xuất',
        readonly=True,
    )
    product_id = fields.Many2one(
        comodel_name='product.product',
        string='Sản phẩm',
        readonly=True,
    )
    date = fields.Date(
        string='Ngày',
        readonly=True,
    )
    shift = fields.Selection(
        selection=SHIFT_SELECTION,
        string='Ca',
        readonly=True,
    )
    qty_defect_leader = fields.Integer(
        string='Lỗi sơ bộ (Tổ trưởng)',
        readonly=True,
    )
    qty_checked_qc = fields.Integer(
        string='SL kiểm (QC)',
        readonly=True,
    )
    qty_defect_qc = fields.Integer(
        string='Lỗi chính thức (QC)',
        readonly=True,
    )
    diff_qty = fields.Integer(
        string='Chênh lệch (SL)',
        readonly=True,
    )
    diff_rate = fields.Float(
        string='Tỷ lệ chênh lệch (%)',
        digits=(6, 2),
        readonly=True,
    )
    is_alert = fields.Boolean(
        string='Cảnh báo lệch',
        readonly=True,
        help='Cờ cảnh báo rà soát khi tỷ lệ chênh lệch vượt ngưỡng cấu hình (mặc định 5% – OQ-02).',
    )

    def init(self):
        tools.drop_view_if_exists(self.env.cr, self._table)
        self.env.cr.execute(f"""
            CREATE OR REPLACE VIEW {self._table} AS (
                WITH log_agg AS (
                    SELECT
                        production_id,
                        date,
                        shift,
                        SUM(qty_defect_prelim)::integer AS qty_defect_leader
                    FROM mes_production_log
                    WHERE state = 'confirmed'
                    GROUP BY production_id, date, shift
                ),
                qc_agg AS (
                    SELECT
                        production_id,
                        date,
                        shift,
                        SUM(qty_checked)::integer AS qty_checked_qc,
                        SUM(qty_defect)::integer AS qty_defect_qc
                    FROM mes_qc_inspection
                    WHERE state = 'confirmed'
                    GROUP BY production_id, date, shift
                ),
                cfg AS (
                    SELECT COALESCE(
                        NULLIF((
                            SELECT value
                            FROM ir_config_parameter
                            WHERE key = 'mes_production_log.diff_alert_threshold'
                            LIMIT 1
                        ), '')::double precision,
                        5.0
                    ) AS threshold
                ),
                joined AS (
                    SELECT
                        COALESCE(l.production_id, q.production_id) AS production_id,
                        COALESCE(l.date, q.date) AS date,
                        COALESCE(l.shift, q.shift) AS shift,
                        COALESCE(l.qty_defect_leader, 0) AS qty_defect_leader,
                        COALESCE(q.qty_checked_qc, 0) AS qty_checked_qc,
                        COALESCE(q.qty_defect_qc, 0) AS qty_defect_qc
                    FROM log_agg l
                    FULL OUTER JOIN qc_agg q
                        ON l.production_id = q.production_id
                        AND l.date = q.date
                        AND l.shift = q.shift
                )
                SELECT
                    ROW_NUMBER() OVER (
                        ORDER BY j.production_id, j.date, j.shift
                    ) AS id,
                    j.production_id,
                    mp.product_id,
                    j.date,
                    j.shift,
                    j.qty_defect_leader,
                    j.qty_checked_qc,
                    j.qty_defect_qc,
                    ABS(j.qty_defect_leader - j.qty_defect_qc)::integer AS diff_qty,
                    CASE
                        WHEN j.qty_checked_qc > 0 THEN
                            ROUND(
                                ((ABS(j.qty_defect_leader - j.qty_defect_qc)::double precision
                                  / j.qty_checked_qc::double precision) * 100.0)::numeric,
                                2
                            )::double precision
                        ELSE 0.0
                    END AS diff_rate,
                    (
                        j.qty_checked_qc > 0
                        AND ((ABS(j.qty_defect_leader - j.qty_defect_qc)::double precision
                              / j.qty_checked_qc::double precision) * 100.0) > cfg.threshold
                    ) AS is_alert
                FROM joined j
                JOIN mrp_production mp ON mp.id = j.production_id
                CROSS JOIN cfg
            )
        """)

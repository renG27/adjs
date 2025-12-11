# -*- coding: utf-8 -*-
from odoo import api, fields, models, _

class StockAdjustmentReportWizard(models.TransientModel):
    _name = 'stock.adjustment.report.wizard'
    _description = 'Wizard Laporan Adjustment Bawaan (KEK)'

    date_start = fields.Datetime(
        string='Date Start',
        required=True,
        default=fields.Datetime.now
    )
    date_end = fields.Datetime(
        string='Date End',
        required=True,
        default=fields.Datetime.now
    )

    def _get_report_domain(self):
        """ Helper untuk mendapatkan domain data untuk kedua aksi. """
        return [
            ('move_id.is_inventory', '=', True), # Filter utama!
            ('state', '=', 'done'),
            ('date', '>=', self.date_start),
            ('date', '<=', self.date_end),
        ]

    def action_submit_kek(self):
        """ Aksi untuk tombol 'SUBMIT' - Tampilkan data di layar """
        self.ensure_one()
        domain = self._get_report_domain()
        
        action = self.env['ir.actions.act_window']._for_xml_id(
            'inventory_adjustments_reporting.action_stock_move_line_report'
        )
        action['domain'] = domain
        return action

    def action_print_xlsx_kek(self):
        """ Aksi untuk tombol 'PINT XLSX' - Cetak ke Excel """
        self.ensure_one()
        domain = self._get_report_domain()
        lines = self.env['stock.move.line'].search(domain)
        
        # PERBAIKAN: Menggunakan ID XML yang singkat
        return self.env.ref('inventory_adjustments_reporting.report_adj_kek_xls').report_action(
            lines, 
            data={'date_start': self.date_start, 'date_end': self.date_end}
        )
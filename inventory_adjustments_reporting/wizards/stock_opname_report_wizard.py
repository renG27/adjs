# -*- coding: utf-8 -*-
from odoo import api, fields, models, _

class StockOpnameReportWizard(models.TransientModel):
    _name = 'stock.opname.report.wizard'
    _description = 'Wizard Laporan Opname Batch'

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
            ('batch_id.state', '=', 'done'),
            ('batch_id.date', '>=', self.date_start),
            ('batch_id.date', '<=', self.date_end),
        ]

    def action_submit(self):
        """ Aksi untuk tombol 'SUBMIT' - Tampilkan data di layar """
        self.ensure_one()
        domain = self._get_report_domain()
        
        # Kita panggil action window dari view baru yang kita buat
        action = self.env['ir.actions.act_window']._for_xml_id(
            'inventory_adjustments_reporting.action_stock_adjustment_batch_line_report'
        )
        action['domain'] = domain
        return action

    def action_print_xlsx(self):
        """ Aksi untuk tombol 'PRINT XLSX' - Cetak ke Excel """
        self.ensure_one()
        domain = self._get_report_domain()
        
        # Cari data berdasarkan domain
        lines = self.env['stock.adjustment.batch.line'].search(domain)
        
        # Kirim data ke template AbstractModel report_xlsx
        return self.env.ref('inventory_adjustments_reporting.report_stock_opname_xls').report_action(
            lines, # Kirim recordset lines
            data={'date_start': self.date_start, 'date_end': self.date_end}
        )
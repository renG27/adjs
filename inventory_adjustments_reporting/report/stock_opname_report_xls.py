# -*- coding: utf-8 -*-
from odoo import models

class StockOpnameReportXLS(models.AbstractModel):
    _name = 'report.inv_adjust_reporting.opname_xls'
    _inherit = 'report.report_xlsx.abstract'
    _description = 'Laporan Stock Opname XLSX'

    def generate_xlsx_report(self, workbook, data, lines):
        # 'lines' adalah recordset 'stock.adjustment.batch.line'
        
        sheet = workbook.add_worksheet('Laporan Opname Batch')
        header_style = workbook.add_format({
            'bold': True, 'bg_color': '#D3D3D3', 'border': 1
        })
        
        headers = [
            "No.", "Tanggal Pelaksanaan", "Referensi Batch", "Penanggung Jawab",
            "Kode Barang", "Nama Barang", "Kategori Barang", "Lokasi",
            "Satuan Barang", "Qty Teoretis", "Qty Hitung", "Selisih Qty",
            "Keterangan (Status)", "Alasan Batch"
        ]
        for col_num, header in enumerate(headers):
            sheet.write(0, col_num, header, header_style)
            sheet.set_column(0, col_num, 18)
        
        row = 1
        for i, line in enumerate(lines, 1):
            sheet.write(row, 0, i)
            # 
            # GUNAKAN FIELD BARU 'batch_date' BUKAN 'line.batch_id.date'
            #
            sheet.write(row, 1, line.batch_date.strftime('%Y-%m-%d %H:%M:%S') if line.batch_date else '')
            sheet.write(row, 2, line.batch_id.name) # .name aman digunakan
            sheet.write(row, 3, line.batch_id.user_id.name) # .name aman
            
            # GUNAKAN FIELD BARU
            sheet.write(row, 4, line.product_code)
            sheet.write(row, 5, line.product_id.name) # .name aman
            sheet.write(row, 6, line.product_category_id.name)
            sheet.write(row, 7, line.location_id.display_name) # .display_name aman
            sheet.write(row, 8, line.product_uom_id.name)
            
            sheet.write(row, 9, line.theoretical_qty)
            sheet.write(row, 10, line.counted_qty)
            sheet.write(row, 11, line.difference)
            
            sheet.write(row, 12, line.status) # Field 'status' baru kita
            
            # GUNAKAN FIELD BARU
            sheet.write(row, 13, line.batch_reason)
            row += 1
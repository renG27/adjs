# -*- coding: utf-8 -*-
from odoo import models

class StockAdjustmentReportXLS(models.AbstractModel):
    _name = 'report.inv_adjust_reporting.adj_kek_xls'
    _inherit = 'report.report_xlsx.abstract'
    _description = 'Laporan Adjustment Bawaan (KEK) XLSX'

    def generate_xlsx_report(self, workbook, data, lines):
        # 'lines' adalah recordset 'stock.move.line'
        
        sheet = workbook.add_worksheet('Laporan Adjustment KEK')
        header_style = workbook.add_format({
            'bold': True, 'bg_color': '#D3D3D3', 'border': 1
        })
        
        headers = [
            "No.", "Tanggal Pelaksanaan", "Kode Barang", "Kategori Barang",
            "Nama Barang", "Satuan Barang", "Jumlah Barang (Sistem)", "Saldo Awal",
            "Jumlah Pemasukan", "Jumlah Pengeluaran", "Penyesuaian",
            "Saldo Akhir", "Hasil Pencacahan", "Keterangan"
        ]
        
        for col_num, header in enumerate(headers):
            sheet.write(0, col_num, header, header_style)
            sheet.set_column(0, col_num, 18)
        
        row = 1
        for i, line in enumerate(lines, 1):
            sheet.write(row, 0, i)
            sheet.write(row, 1, line.date.strftime('%Y-%m-%d %H:%M:%S') if line.date else '')
            sheet.write(row, 2, line.product_code)
            sheet.write(row, 3, line.product_category_id.name)
            sheet.write(row, 4, line.product_id.name)
            sheet.write(row, 5, line.product_uom_id.name)
            
            sheet.write(row, 6, line.adj_theoretical_qty) # Jumlah Barang
            sheet.write(row, 7, line.adj_theoretical_qty) # Saldo Awal
            
            sheet.write(row, 8, line.adj_pemasukan)
            sheet.write(row, 9, line.adj_pengeluaran)
            sheet.write(row, 10, line.qty_done)
            
            # 
            # INI ADALAH PERBAIKANNYA:
            # Mengganti 'inventory_quantity' dengan field baru 'adj_saldo_akhir'
            #
            sheet.write(row, 11, line.adj_saldo_akhir) # Saldo Akhir
            sheet.write(row, 12, line.adj_saldo_akhir) # Hasil Pencacahan
            
            sheet.write(row, 13, line.adj_keterangan)
            
            row += 1
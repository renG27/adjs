# -*- coding: utf-8 -*-
from odoo import api, fields, models

class StockMoveLine(models.Model):
    _inherit = 'stock.move.line'

    # === Field-field Related untuk Laporan ===
    
    # Ini adalah field untuk 'Saldo Awal' / 'Jumlah Barang (Sistem)'
    # Kita mengambilnya dari 'move_id' (induknya)
    adj_theoretical_qty = fields.Float(
        related='move_id.product_uom_qty',
        string='Saldo Awal (Internal)',
        store=True
    )
    product_code = fields.Char(
        related='product_id.default_code',
        string='Kode Barang',
        store=True,
        readonly=True
    )
    product_category_id = fields.Many2one(
        related='product_id.categ_id',
        string='Kategori Barang',
        store=True,
        readonly=True
    )
    product_uom_id = fields.Many2one(
        related='product_id.uom_id',
        string='Satuan Barang',
        store=True,
        readonly=True
    )

    # === Field-field Computed Sesuai Permintaan Anda ===
    
    adj_pemasukan = fields.Float(
        string='Jumlah Pemasukan',
        compute='_compute_adjustment_fields',
        store=True
    )
    adj_pengeluaran = fields.Float(
        string='Jumlah Pengeluaran',
        compute='_compute_adjustment_fields',
        store=True
    )
    adj_keterangan = fields.Char(
        string='Keterangan',
        compute='_compute_adjustment_fields',
        store=True
    )
    
    # PERBAIKAN: Field baru untuk "Saldo Akhir" / "Hasil Pencacahan"
    adj_saldo_akhir = fields.Float(
        string='Saldo Akhir',
        compute='_compute_adjustment_fields',
        store=True
    )

    # PERBAIKAN: Tambahkan 'adj_theoretical_qty' (dari related) ke depends
    @api.depends('qty_done', 'move_id.is_inventory', 'adj_theoretical_qty')
    def _compute_adjustment_fields(self):
        """
        Menghitung field Pemasukan, Pengeluaran, Keterangan, dan Saldo Akhir
        hanya untuk transaksi adjustment inventaris.
        """
        for line in self:
            if line.move_id and line.move_id.is_inventory:
                # 1. Hitung Pemasukan / Pengeluaran
                if line.qty_done > 0:
                    line.adj_pemasukan = line.qty_done
                    line.adj_pengeluaran = 0.0
                else:
                    line.adj_pemasukan = 0.0
                    line.adj_pengeluaran = abs(line.qty_done) # Selalu positif

                # 2. Tentukan Keterangan
                if line.qty_done > 0:
                    line.adj_keterangan = "Selisih Lebih"
                elif line.qty_done < 0:
                    line.adj_keterangan = "Selisih Kurang"
                else:
                    line.adj_keterangan = "Sesuai"
                    
                # 3. PERBAIKAN: Hitung Saldo Akhir secara manual
                #    Saldo Akhir = Saldo Awal + Penyesuaian
                line.adj_saldo_akhir = line.adj_theoretical_qty + line.qty_done
            
            else:
                # Jika bukan adjustment, set ke 0 atau False
                line.adj_pemasukan = 0.0
                line.adj_pengeluaran = 0.0
                line.adj_keterangan = ''
                line.adj_saldo_akhir = 0.0 # Set default 0
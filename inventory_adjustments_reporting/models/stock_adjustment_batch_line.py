# -*- coding: utf-8 -*-
from odoo import api, fields, models

class StockAdjustmentBatchLine(models.Model):
    _inherit = 'stock.adjustment.batch.line'

    # Field 'status' (Keterangan) baru yang dihitung secara otomatis
    status = fields.Char(
        string='Keterangan',
        compute='_compute_status',
        store=False # Tidak perlu disimpan di DB, hanya untuk laporan
    )

    # ----------------------------------------------------
    # TAMBAHKAN SEMUA FIELD 'RELATED' DI BAWAH INI
    # ----------------------------------------------------
    
    # Fields related ke Batch (batch_id)
    batch_date = fields.Datetime(
        related='batch_id.date',
        string='Tanggal Pelaksanaan',
        store=True # Kita 'store=True' agar bisa di-group by
    )
    batch_reason = fields.Text(
        related='batch_id.reason',
        string='Alasan Batch',
        store=True
    )

    # Fields related ke Produk (product_id)
    product_code = fields.Char(
        related='product_id.default_code',
        string='Kode Barang',
        store=True
    )
    product_category_id = fields.Many2one(
        related='product_id.categ_id',
        string='Kategori Barang',
        store=True
    )
    product_uom_id = fields.Many2one(
        related='product_id.uom_id',
        string='Satuan Barang',
        store=True
    )
    # ----------------------------------------------------


    @api.depends('difference')
    def _compute_status(self):
        for line in self:
            if line.difference > 0:
                line.status = "Selisih Lebih"
            elif line.difference < 0:
                line.status = "Selisih Kurang"
            else:
                line.status = "Sesuai"
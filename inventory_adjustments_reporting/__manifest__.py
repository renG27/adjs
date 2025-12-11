# -*- coding: utf-8 -*-
{
    'name': "Laporan Inventory Adjustments",
    'summary': """
        Menyediakan laporan XLSX dan wizard untuk modul
        Inventory Adjustments Extension.""",
    'author': "DPS-2025",
    'category': 'Warehouse/Reporting',
    'version': '16.0.1.0.0',
    'depends': [
        'inventory_adjustments_extension', # Penting!
        'report_xlsx',                   # Penting!
    ],
    'data': [
        'security/ir.model.access.csv',
        'views/stock_opname_report_wizard_views.xml',
        'views/stock_adjustment_batch_line_views.xml',
        'views/stock_adjustment_report_wizard_views.xml',
        'views/stock_move_line_report_views.xml',
        'views/report_menu_views.xml',
    ],
    'installable': True,
    'application': False,
}
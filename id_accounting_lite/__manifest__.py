{   'name': 'NusaAccounting Lite (SAK IAI CoA & KSPKI Starter)',
    'version': '18.0.1.0.0',
    'category': 'Accounting/Localization',
    'summary': 'Free Indonesian SAK IAI Chart of Accounts & 4-Pillar KSPKI Starter for Odoo 18 CE',
    'description': '\n'
                   'NusaAccounting Lite (Free Community Edition)\n'
                   '=============================================\n'
                   'Paket pembuka gratis (Freemium Starter) berbasis SAK IAI untuk Odoo 18 CE:\n'
                   '- Chart of Accounts SAK IAI Lengkap (200+ Akun & Account Groups)\n'
                   '- Pemilih Standar 4 Pilar KSPKI (SAK EP 2025, SAK Indonesia, SAK '
                   'Internasional, SAK EMKM)\n'
                   '- Tautan Rujukan Resmi IAI (iaiglobal.or.id) & Panduan Upgrade ke '
                   'NusaAccounting Pro\n'
                   '\n'
                   'Ingin mencoba fitur Pro (e-Faktur PMK 131/2024, e-Bupot Coretax XML, e-Billing '
                   'Deposit,\n'
                   'SPT 2121 Excel, Dual-Book Assets Bab 17/29, Multi-Journal Channel Routing, & '
                   'Dashboard)?\n'
                   'Gunakan Live Demo Interaktif pada tombol Live Preview atau hubungi '
                   'susilojkt@gmail.com.\n'
                   '    ',
    'author': 'Susilo R',
    'maintainer': 'Susilo R',
    'support': 'susilojkt@gmail.com',
    'license': 'LGPL-3',
    'live_test_url': 'https://demo.nusaaccounting.id',
    'depends': ['account', 'l10n_id'],
    'data': [   'security/ir.model.access.csv',
                'data/psak_iai_account_groups.xml',
                'data/psak_iai_chart_of_accounts.xml',
                'views/lite_views.xml'],
    'images': [   'static/description/banner.png',
                  'static/description/img/05_help_rujukan_iai.png',
                  'static/description/img/01_dashboard.png',
                  'static/description/img/02_efaktur_coretax.png',
                  'static/description/img/03_channel_routing.png',
                  'static/description/img/04_dual_book_assets.png'],
    'installable': True,
    'application': True,
    'auto_install': False}

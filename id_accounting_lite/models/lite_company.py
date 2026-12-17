from odoo import models, fields


LITE_UPGRADE_HTML = """
<div style="font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Arial, sans-serif; line-height: 1.65; color: #0f172a; background: #f8fafc; padding: 16px; border-radius: 12px;">
    <div style="background: #ffffff; border: 1px solid #e2e8f0; border-top: 4px solid #2563eb; padding: 18px 22px; border-radius: 12px; margin-bottom: 14px;">
        <h3 style="margin: 0 0 6px 0; color: #0f172a;">NusaAccounting Lite vs NusaAccounting Pro (OPL-1)</h3>
        <p style="margin: 0; color: #64748b;">Anda sedang menggunakan edisi <b>Free Community Lite</b> (SAK IAI Chart of Accounts &amp; Selector 4 Pilar KSPKI).</p>
    </div>
    <table class="table table-sm table-bordered" style="background: #ffffff;">
        <thead>
            <tr style="background: #f1f5f9;">
                <th>Fitur / Modul</th>
                <th>Lite (Free LGPL-3)</th>
                <th>Pro Commercial (OPL-1)</th>
            </tr>
        </thead>
        <tbody>
            <tr><td>Chart of Accounts SAK IAI (200+ Akun &amp; Groups)</td><td>&#9989; Termasuk</td><td>&#9989; Termasuk</td></tr>
            <tr><td>Pemilih Pilar KSPKI (SAK EP 2025 / SAK Indonesia / EMKM)</td><td>&#9989; Label Pilar</td><td>&#9989; Engine Penuh + Transisi Bab 35 &amp; Alias Historis</td></tr>
            <tr><td>Laporan Keuangan OCA Bridges (<code>AGPL-3</code>)</td><td>Opsional install terpisah</td><td>&#9989; Terintegrasi (MIS Builder, QWeb Bab 7/17.33, XLSX)</td></tr>
            <tr><td>e-Faktur Coretax XML + PMK 131/2024 (11/12) + Adjustment</td><td>&mdash;</td><td>&#9989; Modul <code>id_accounting_efaktur</code></td></tr>
            <tr><td>e-Bupot Unifikasi XML + e-Billing Deposit 411618-100 + SPT 2121</td><td>&mdash;</td><td>&#9989; Modul <code>ebupot</code>, <code>ebilling</code>, &amp; <code>spt2121</code></td></tr>
            <tr><td>Dual-Book Assets (Bab 17 Revaluasi + Bab 29 Pajak Tangguhan)</td><td>&mdash;</td><td>&#9989; Modul <code>id_accounting_assets</code> + Core</td></tr>
            <tr><td>Fiscal Position Multi-Journal Channel Routing &amp; Audit Trail KAP</td><td>&mdash;</td><td>&#9989; Modul <code>core</code> &amp; <code>audit</code></td></tr>
            <tr><td>NusaAccounting Control Center Dashboard &amp; Migrasi DB Read-Only</td><td>&mdash;</td><td>&#9989; Modul <code>dashboard</code> &amp; <code>migration</code></td></tr>
        </tbody>
    </table>
    <div style="background: #eff6ff; border-left: 4px solid #2563eb; padding: 12px 16px; border-radius: 6px;">
        <b>Coba Fitur Pro Secara Langsung Tanpa Risiko:</b><br/>
        Kunjungi Live Sandbox Demo atau hubungi <b>susilojkt@gmail.com</b> untuk trial 7 hari on-premise / pembelian lisensi resmi NusaAccounting Pro.
    </div>
</div>
"""


class ResCompanyLite(models.Model):
    _inherit = 'res.company'

    nusa_lite_sak_standard = fields.Selection([
        ('sak_ep', 'SAK Indonesia untuk Entitas Privat / SAK EP (Pilar 3 - Efektif 2025)'),
        ('sak_indonesia', 'SAK Indonesia / PSAK 3-Digit (Pilar 2)'),
        ('sak_internasional', 'SAK Internasional (Pilar 1)'),
        ('sak_emkm', 'SAK Indonesia untuk EMKM (Pilar 4)'),
    ], string='Standar Akuntansi KSPKI (Lite)', default='sak_ep')


class NusaAccountingLiteShowcase(models.TransientModel):
    _name = 'nusaaccounting.lite.upgrade'
    _description = 'NusaAccounting Lite vs Pro Comparison'

    comparison_html = fields.Html(default=lambda self: LITE_UPGRADE_HTML, readonly=True)

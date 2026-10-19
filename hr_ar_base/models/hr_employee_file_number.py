# Part of hr_ar_base. See LICENSE file for full copyright and licensing details.

from odoo import api, fields, models, _
from odoo.exceptions import ValidationError


class HrEmployee(models.Model):
    # The file number ("legajo") identifies the employee within the employer
    # company and doesn't change across versions/contracts, so it lives
    # directly on hr.employee instead of hr.version (unlike the CUIT/CUIL).
    _inherit = "hr.employee"

    l10n_ar_file_number = fields.Integer(
        string="File number",
        groups="hr.group_hr_user",
        tracking=True,
        copy=False,
        aggregator=None,
    )

    # Integer fields store 0 when empty, so 0 means "no file number" and is
    # excluded from the uniqueness check. Archived employees are included.
    _l10n_ar_file_number_company_uniq = models.UniqueIndex(
        "(company_id, l10n_ar_file_number) WHERE l10n_ar_file_number <> 0",
        "This file number is already assigned to another employee of the same company.",
    )

    @api.constrains("l10n_ar_file_number")
    def _check_l10n_ar_file_number(self):
        for employee in self:
            if employee.l10n_ar_file_number < 0:
                raise ValidationError(_("The file number must be a positive number."))

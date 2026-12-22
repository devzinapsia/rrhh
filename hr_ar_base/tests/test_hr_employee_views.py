# Part of hr_ar_base. See LICENSE file for full copyright and licensing details.

from lxml import etree

from odoo.tests.common import TransactionCase, tagged


@tagged("post_install", "-at_install")
class TestHrEmployeeViews(TransactionCase):

    def _get_arch(self, xmlid, view_type):
        view = self.env.ref(xmlid)
        return etree.fromstring(self.env["hr.employee"].get_view(view_id=view.id, view_type=view_type)["arch"])

    def test_form_position(self):
        arch = self._get_arch("hr.view_employee_form", "form")
        self.assertTrue(
            arch.xpath("//group[@name='citizenship']/field[@name='identification_id']"
                       "/following-sibling::*[1][@name='l10n_ar_cuil']"),
            "The CUIT/CUIL should come right after the identification number",
        )
        self.assertTrue(arch.xpath("//page[@name='work_information']//field[@name='l10n_ar_file_number']"))

    def test_search_fields_are_outside_the_search_panel(self):
        # A field inside <searchpanel> is a side filter, not a search bar field.
        arch = self._get_arch("hr.view_employee_filter", "search")
        names = [node.get("name") for node in arch.xpath("/search/field")]
        self.assertEqual(names[:3], ["name", "l10n_ar_file_number", "l10n_ar_cuil"])
        self.assertFalse(arch.xpath("//searchpanel/field[starts-with(@name, 'l10n_ar_')]"))

# Part of hr_ar_base. See LICENSE file for full copyright and licensing details.

from psycopg2 import IntegrityError

from odoo.exceptions import ValidationError
from odoo.tests.common import TransactionCase, tagged
from odoo.tools import mute_logger


@tagged("post_install", "-at_install")
class TestHrEmployeeFileNumber(TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.company_a = cls.env.company
        cls.company_b = cls.env["res.company"].create({"name": "Other Company"})

    def _create_employee(self, name, company, file_number):
        employee = self.env["hr.employee"].create({
            "name": name,
            "company_id": company.id,
            "l10n_ar_file_number": file_number,
        })
        employee.flush_recordset()
        return employee

    def test_file_number_saves(self):
        employee = self._create_employee("Employee", self.company_a, 1234)
        self.assertEqual(employee.l10n_ar_file_number, 1234)

    def test_duplicate_same_company_raises(self):
        self._create_employee("First Employee", self.company_a, 100)
        with mute_logger("odoo.sql_db"), self.assertRaises(IntegrityError):
            self._create_employee("Second Employee", self.company_a, 100)

    def test_duplicate_includes_archived_employees(self):
        archived = self._create_employee("Archived Employee", self.company_a, 200)
        archived.active = False
        with mute_logger("odoo.sql_db"), self.assertRaises(IntegrityError):
            self._create_employee("New Employee", self.company_a, 200)

    def test_same_number_other_company_allowed(self):
        self._create_employee("First Employee", self.company_a, 300)
        other = self._create_employee("Employee In Other Company", self.company_b, 300)
        self.assertEqual(other.l10n_ar_file_number, 300)

    def test_empty_file_number_can_repeat(self):
        first = self._create_employee("First Employee", self.company_a, False)
        second = self._create_employee("Second Employee", self.company_a, False)
        self.assertFalse(first.l10n_ar_file_number)
        self.assertFalse(second.l10n_ar_file_number)

    def test_negative_file_number_raises(self):
        with self.assertRaises(ValidationError):
            self._create_employee("Negative Employee", self.company_a, -5)

    def test_file_number_searchable(self):
        employee = self._create_employee("Searchable Employee", self.company_a, 4242)
        found = self.env["hr.employee"].search([("l10n_ar_file_number", "=", 4242)])
        self.assertEqual(found, employee)

    def test_field_present_in_views(self):
        views = {
            "form": self.env.ref("hr.view_employee_form"),
            "kanban": self.env.ref("hr.hr_kanban_view_employees"),
            "list": self.env.ref("hr.view_employee_tree"),
            "search": self.env.ref("hr.view_employee_filter"),
        }
        for view_type, view in views.items():
            with self.subTest(view_type=view_type):
                result = self.env["hr.employee"].get_view(view_id=view.id, view_type=view_type)
                self.assertIn(
                    "l10n_ar_file_number", result["models"]["hr.employee"],
                    "Field missing from %s view" % view_type,
                )

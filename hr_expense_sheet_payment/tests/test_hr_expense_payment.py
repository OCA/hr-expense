# Copyright 2019 Tecnativa - Ernesto Tejeda
# Copyright 2021 Ecosoft Co., Ltd (http://ecosoft.co.th/)
# Copyright 2024 Tecnativa - Víctor Martínez
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

from odoo.tests import Form, tagged

from odoo.addons.hr_expense.tests.common import TestExpenseCommon


@tagged("-at_install", "post_install")
class TestHrExpensePayment(TestExpenseCommon):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.expense = cls.create_expenses(
            {
                "payment_mode": "own_account",
                "total_amount_currency": 10.0,
            }
        )
        cls.expense |= cls.create_expenses(
            {
                "payment_mode": "own_account",
                "total_amount_currency": 20.0,
            }
        )
        res = cls.expense.action_submit_expenses()
        cls.expense_sheet = cls.env[res["res_model"]].browse(res["res_id"])
        cls.expense_sheet.action_submit()
        cls.expense_sheet.action_approve()
        cls.expense_sheet.action_post()

    def _get_payment_wizard(self):
        res = self.expense_sheet.action_register_payment()
        register_form = Form(self.env[res["res_model"]].with_context(**res["context"]))
        register_form.journal_id = self.company_data["default_journal_bank"]
        return register_form.save()

    def test_register_payment(self):
        payment_wizard = self._get_payment_wizard()
        self.assertEqual(
            payment_wizard.line_ids.move_id,
            self.expense_sheet.account_move_ids,
        )
        self.assertEqual(payment_wizard.amount, 30)
        payment_wizard.action_create_payments()
        self.assertEqual(self.expense_sheet.amount_residual, 0)
        self.assertEqual(self.expense_sheet.payment_state, "paid")
        self.assertEqual(self.expense_sheet.state, "paid")
        for expense in self.expense:
            self.assertEqual(expense.amount_residual, 0)
            self.assertEqual(expense.state, "paid")

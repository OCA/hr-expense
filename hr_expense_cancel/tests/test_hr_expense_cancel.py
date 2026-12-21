# Copyright 2019 Tecnativa - Ernesto Tejeda
# Copyright 2024 Tecnativa - Víctor Martínez
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

from odoo.exceptions import UserError
from odoo.tests import Form, tagged

from odoo.addons.hr_expense.tests.common import TestExpenseCommon


@tagged("-at_install", "post_install")
class TestHrExpenseCancel(TestExpenseCommon):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.expense = cls.create_expenses({"payment_mode": "own_account"})
        cls.expense.action_submit()
        cls.expense.action_approve()

    def _get_payment_wizard(self):
        action = self.expense.action_pay()
        register_form = Form(
            self.env[action["res_model"]].with_context(**action["context"])
        )
        register_form.journal_id = self.company_data["default_journal_bank"]
        return register_form.save()

    def test_action_cancel_posted(self):
        self.post_expenses_with_wizard(self.expense)
        self.assertFalse(self.expense._get_cancel_payments())
        self.assertTrue(self.expense.account_move_id)
        self.expense.action_cancel()
        self.assertFalse(self.expense._get_cancel_payments())
        self.assertFalse(self.expense.account_move_id)

    def test_action_cancel_no_update_posted(self):
        journals = (
            self.company_data["default_journal_bank"]
            | self.company_data["default_journal_purchase"]
        )
        journals.write({"restrict_mode_hash_table": True})
        with self.assertRaises(UserError):
            self.test_action_cancel_own_account()
        with self.assertRaises(UserError):
            self.test_action_cancel_company_account()

    def test_action_cancel_company_account(self):
        self.expense.payment_mode = "company_account"
        self.expense.payment_method_line_id = self.outbound_payment_method_line
        self.post_expenses_with_wizard(self.expense)
        self.assertTrue(self.expense.account_move_id)
        self.expense.action_cancel()
        self.assertFalse(self.expense.account_move_id)

    def test_action_cancel_own_account(self):
        self.post_expenses_with_wizard(self.expense)
        payment_wizard = self._get_payment_wizard()
        payment_wizard.action_create_payments()
        payments = self.expense._get_cancel_payments()
        self.assertTrue(payments)
        self.expense.action_cancel()
        self.assertEqual(payments.state, "canceled")

    def test_action_cancel_batch(self):
        expense = self.create_expenses(
            {"payment_mode": "own_account", "total_amount_currency": 20.0}
        )
        expense.action_submit()
        expense.action_approve()
        expenses = self.expense | expense
        self.post_expenses_with_wizard(expenses)
        moves = expenses.account_move_id
        self.assertTrue(moves)
        expenses.action_cancel()
        self.assertFalse(moves.exists())
        self.assertFalse(expenses.account_move_id)
        for expense in expenses:
            self.assertEqual(expense.state, "submitted")

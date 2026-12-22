# Copyright 2026 Tecnativa - Pilar Vargas
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl.html).

from odoo.tests import tagged

from odoo.addons.hr_expense_sheet.tests.common import TestHrExpenseSheetCommon


@tagged("-at_install", "post_install")
class TestHrExpenseSheetCancel(TestHrExpenseSheetCommon):
    def test_action_cancel(self):
        sheet = self.create_expense_report()
        sheet.action_submit()
        sheet.action_approve()
        sheet.action_post()
        moves = sheet.account_move_ids
        self.assertEqual(sheet.state, "posted")
        self.assertTrue(moves)
        sheet.action_cancel()
        self.assertFalse(moves.exists())
        self.assertFalse(sheet.account_move_ids)
        self.assertEqual(sheet.state, "submitted")
        self.assertEqual(sheet.expense_line_ids.state, "submitted")

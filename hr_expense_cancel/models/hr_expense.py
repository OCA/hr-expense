# Copyright 2019 Tecnativa - Ernesto Tejeda
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl.html).

from odoo import models
from odoo.exceptions import AccessError, UserError


class HrExpense(models.Model):
    _inherit = "hr.expense"

    def _get_cancel_payments(self):
        moves = self.account_move_id
        return (moves.reconciled_payment_ids | moves.origin_payment_id).filtered(
            lambda payment: payment.state != "canceled"
        )

    def action_cancel(self):
        if not self.env.user.has_group("account.group_account_manager"):
            raise AccessError(
                self.env._("Only accounting managers can cancel related operations.")
            )
        self.check_access("write")
        if any(
            expense.state not in ("posted", "in_payment", "paid") for expense in self
        ):
            raise UserError(self.env._("Only posted or paid expenses can be canceled."))
        account_moves = self.account_move_id
        if account_moves.sudo().expense_ids - self:
            raise UserError(
                self.env._("Select all expenses sharing the same journal entry.")
            )
        payments = self._get_cancel_payments()
        payment_documents = payments.sudo().invoice_ids
        payment_documents |= (
            self.env["account.move"]
            .sudo()
            .search([("reconciled_payment_ids", "in", payments.ids)])
        )
        if payment_documents - account_moves:
            raise UserError(
                self.env._(
                    "Some payments are linked to other documents. "
                    "Cancel those payments separately before canceling these expenses."
                )
            )
        self._remove_move_reconcile(payments, account_moves)
        payments.filtered(lambda payment: payment.state != "draft").action_draft()
        payments.action_cancel()
        account_moves = account_moves.exists()
        account_moves.filtered(lambda move: move.state != "cancel").button_cancel()
        account_moves.with_context(force_delete=True).unlink()
        self.sudo().write(
            {
                "account_move_id": False,
                "approval_state": "submitted",
                "approval_date": False,
            }
        )
        self.update_activities_and_mails()

    def _remove_move_reconcile(self, payments, account_moves):
        """Remove reconciliations between expense entries and their payments."""
        payment_lines = payments.move_id.line_ids
        expense_lines = account_moves.line_ids
        reconciliations = (
            expense_lines.matched_debit_ids | expense_lines.matched_credit_ids
        ).filtered(
            lambda partial: partial.debit_move_id in payment_lines
            or partial.credit_move_id in payment_lines
        )
        reconciliations.unlink()

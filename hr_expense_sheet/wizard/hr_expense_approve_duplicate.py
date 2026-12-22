# Copyright 2026 Ecosoft Co., Ltd. (http://ecosoft.co.th)
# Part of Odoo. See LICENSE file for full copyright and licensing details.

from odoo import models


class HrExpenseApproveDuplicate(models.TransientModel):
    _inherit = "hr.expense.approve.duplicate"

    def action_approve(self):
        # The wizard only holds the duplicates: approve the other expenses of their
        # reports in the same call, so that each report gets a single receipt.
        self.expense_ids |= self.expense_ids.sheet_id.expense_line_ids
        return super().action_approve()

import {ExpenseKanbanController} from "@hr_expense/views/kanban";
import {getExpenseReportControllerPatch} from "./expense_report_patch.esm";
import {patch} from "@web/core/utils/patch";

patch(ExpenseKanbanController.prototype, getExpenseReportControllerPatch());

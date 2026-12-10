/**
 * Behaviour shared by the controllers of the expense list and kanban views.
 *
 * Both controllers get their Submit/Approve/Post actions from the upstream
 * `ExpenseCollectionAction` mixin, which is a class factory: every view ends up with
 * its own class, so there is no common prototype to patch. This function returns a
 * *new* object on each call because `patch()` sets the prototype of the object it
 * receives (that is what makes `super` work), so it cannot be shared between patches.
 *
 * Usage: patch(SomeExpenseController.prototype, getExpenseReportControllerPatch());
 */
export function getExpenseReportControllerPatch() {
    return {
        // Expenses linked to a report must be handled from the report.
        _displayAction(action) {
            const records = this.model.root.selection;
            return (
                super._displayAction(action) &&
                records.every((record) => !record.data.sheet_id)
            );
        },
        displayCreateReport() {
            const usesSampleData = this.model.useSampleModel;
            const records = this.model.root.selection;
            return (
                !usesSampleData &&
                records.length &&
                records.some((record) => record.data.state === "draft") &&
                records.some((record) => !record.data.sheet_id)
            );
        },
        async action_show_expenses_to_submit() {
            const records = this.model.root.selection;
            const res = await this.orm.call(
                this.model.config.resModel,
                "get_expenses_to_submit",
                [records.map((record) => record.resId)]
            );
            if (res) {
                await this.actionService.doAction(res, {});
            }
        },
    };
}

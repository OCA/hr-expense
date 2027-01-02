import {X2ManyField, x2ManyField} from "@web/views/fields/x2many/x2many_field";
import {ListRenderer} from "@web/views/list/list_renderer";
import {registry} from "@web/core/registry";
import {useService} from "@web/core/utils/hooks";

export class ExpenseLinesListRenderer extends ListRenderer {
    setup() {
        super.setup();
        this.store = useService("mail.store");

        this.sheetId = this.env.model.root.resId;
        this.sheetThread = this.store["mail.thread"].insert({
            model: "hr.expense.sheet",
            id: this.sheetId,
        });
    }

    /** @override **/
    async onCellClicked(record, column, ev, newWindow) {
        const attachmentChecksum = record.data.message_main_attachment_checksum;

        if (
            attachmentChecksum &&
            this.sheetThread.message_main_attachment_id?.checksum !== attachmentChecksum
        ) {
            const attachment = this.sheetThread.attachments.find(
                (att) => att.checksum === attachmentChecksum
            );
            if (attachment) {
                this.sheetThread.message_main_attachment_id = attachment;
            }
        }
        return super.onCellClicked(record, column, ev, newWindow);
    }
}

export class ExpenseLinesWidget extends X2ManyField {
    static components = {
        ...X2ManyField.components,
        ListRenderer: ExpenseLinesListRenderer,
    };

    setup() {
        super.setup();
        this.canOpenRecord = false;
    }

    get isMany2Many() {
        // The field is used like a many2many to allow for adding existing lines to the sheet.
        return true;
    }
}

export const expenseLinesWidget = {
    ...x2ManyField,
    component: ExpenseLinesWidget,
    additionalClasses: ["o_field_many2many"],
};

registry.category("fields").add("expense_lines_widget", expenseLinesWidget);

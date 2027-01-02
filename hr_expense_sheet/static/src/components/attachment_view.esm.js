import {AttachmentView} from "@mail/core/common/attachment_view";
import {patch} from "@web/core/utils/patch";

patch(AttachmentView.prototype, {
    get displayName() {
        if (this.thread().model === "hr.expense.sheet") {
            return (
                this.thread().message_main_attachment_id.res_name || this.thread().name
            );
        }
        return super.displayName;
    },
});

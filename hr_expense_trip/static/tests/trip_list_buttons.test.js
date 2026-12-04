import {
    contains,
    defineModels,
    fields,
    models,
    mountView,
} from "@web/../tests/web_test_helpers";
import {describe, expect, test} from "@odoo/hoot";
import {defineMailModels} from "@mail/../tests/mail_test_helpers";

describe.current.tags("desktop");

class Trip extends models.Model {
    _name = "hr.trip";

    name = fields.Char();
}

class Expense extends models.Model {
    _name = "hr.expense";

    name = fields.Char();
    state = fields.Selection({
        selection: [
            ["draft", "Draft"],
            ["submitted", "Submitted"],
            ["approved", "Approved"],
            ["posted", "Posted"],
        ],
    });
    trip_id = fields.Many2one({relation: "hr.trip"});

    _records = [
        {id: 1, name: "Taxi", state: "draft", trip_id: false},
        {id: 2, name: "Hotel", state: "draft", trip_id: 1},
        {id: 3, name: "Train", state: "posted", trip_id: false},
    ];
}

Trip._records = [{id: 1, name: "Trip"}];

defineMailModels();
defineModels([Trip, Expense]);

const arch = `
    <list js_class="hr_expense_tree">
        <field name="name"/>
        <field name="state"/>
        <field name="trip_id"/>
    </list>`;

async function selectRow(index) {
    await contains(`.o_data_row:eq(${index}) .o_list_record_selector input`).click();
}

describe("hr_expense_trip", () => {
    test("Create Trip shows for selected expenses without trip", async () => {
        await mountView({type: "list", resModel: "hr.expense", arch});
        expect("button:contains(Create Trip)").toHaveCount(0);

        await selectRow(0);
        expect("button:contains(Create Trip)").toHaveCount(1);

        // Already linked to a trip
        await selectRow(1);
        expect("button:contains(Create Trip)").toHaveCount(0);
    });

    test("Create Trip hidden for posted expenses", async () => {
        await mountView({type: "list", resModel: "hr.expense", arch});
        await selectRow(2);
        expect("button:contains(Create Trip)").toHaveCount(0);
    });
});

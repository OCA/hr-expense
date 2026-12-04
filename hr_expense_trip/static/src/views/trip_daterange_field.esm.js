import {DateTimeField, dateRangeField} from "@web/views/fields/datetime/datetime_field";
import {DateTimePicker, dateTimePickerProps} from "@web/core/datetime/datetime_picker";
import {Time} from "@web/core/l10n/time";
import {patch} from "@web/core/utils/patch";
import {registry} from "@web/core/registry";
import {t} from "@odoo/owl";

/**
 * Optional time used by the picker for empty values, instead of the current
 * hour. Without the prop, the standard behaviour is kept.
 */
patch(dateTimePickerProps, {
    defaultTime: t.object().optional(),
});

patch(DateTimePicker.prototype, {
    getTimeValues(props, values) {
        const timeValues = super.getTimeValues(props, values);
        if (props.defaultTime) {
            for (const [index, value] of values.entries()) {
                if (!value && timeValues[index]) {
                    timeValues[index] = new Time(props.defaultTime);
                }
            }
        }
        return timeValues;
    },
});

export class TripDateRangeField extends DateTimeField {
    getPickerProps() {
        // Trips start and end at midnight unless the user sets another time.
        return {
            ...super.getPickerProps(),
            defaultTime: {hour: 0, minute: 0, second: 0},
        };
    }
}

export const tripDateRangeField = {
    ...dateRangeField,
    component: TripDateRangeField,
};

registry.category("fields").add("trip_daterange", tripDateRangeField);

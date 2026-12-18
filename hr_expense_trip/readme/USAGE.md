1. Go to *Expenses > My Trips* and create a new trip.
2. Fill in the trip name, dates, employee, and optional partner/reason.
3. Click *Request Approval*:
   In this step, pre-trip approvals can be handled, and additional workflows
   can be triggered after approval (for example an A1 certificate process).
   - If **Require Trip Approval** is disabled (default), the trip moves
     directly to *Collect Receipts*.
   - Otherwise, if the requester is already an allowed approver for that trip,
     it is approved immediately without creating an activity.
   - Otherwise, a *Trip Approval Request* activity is created for the
     employee's manager (or the expense approver if no manager is set). The
     activity is marked as done when the trip is approved.
4. In the *Expenses* tab, use *Add* to select existing draft expenses for the
   same employee, then save.
5. Click an expense line to open the *hr.expense* form when you need to review
   or edit that expense.
6. When all expenses are complete, click *Mark as Done* to finalize the trip
   and attach the generated trip report in chatter. If you click
   *Add More Receipts* and mark the trip as done again, the report is updated.
7. To create the journal entries of the approved expenses, click *Create
   Journal Entry* (visible only when the trip is done and all its expenses are
   approved). This creates the entries and attaches the trip PDF to each of
   them.
8. Once all journal entries of the trip are paid, the trip moves to *Paid*.
   If a payment is removed again and a journal entry is no longer paid, the
   trip returns to *Done*.

Use the *Note* tab to add remarks to the trip, for example about missing
receipts. The note is printed on the trip report below the expenses.


Role behavior
-------------

- Employees can create and edit their own trips.
- Managers/approvers can view and approve trips they are responsible for.
- Expense administrators can edit all trips.
- After a trip is approved, only managers/administrators can edit trip
  information.
- The *Expenses* tab remains editable until the trip reaches *Done*.
- A trip in state *Done* or *Paid* is locked for everyone, including administrators:
  neither the trip information nor its expenses can be changed and the trip
  cannot be deleted. Expenses can no longer be linked to or unlinked from the
  trip. Click *Add More Receipts* to reopen the trip.

Manager processing menu
-----------------------

Managers can open *Expenses > Trip to Process* to review requested trips where
they are responsible as manager.

Create Journal Entry feature
----------------------------

Approving an expense that is linked to a trip creates no journal entry, unlike
other expenses. The trip creates them all together instead: the *Create
Journal Entry* button is displayed when all expenses linked to the trip are
approved and the trip is in state done. Clicking this button will:

1. Create one draft receipt for the expenses paid by the employee, with the
   trip as reference, and the entries of the expenses paid by the company.
2. Attach the trip PDF report and the trip and expense attachments to each of
   them.

The accountant then posts the draft entries as usual.

Configuration
-------------

To require a manager approval for trips, go to *Expenses > Configuration >
Settings* and in the *Trips* section enable *Require Trip Approval*.

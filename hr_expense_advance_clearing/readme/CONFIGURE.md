**Employee advance account**

1. Using a user account with **Show Full Accounting Features**, open
   **Products** and search for **Employee Advance**. The module creates this
   product automatically.
2. Open the product and go to **Accounting > Expense Account**. Select the
   account your company uses for employee advances.
3. Check that the account is of type **Current Assets** and has **Allow
   Reconciliation** enabled. If you need to create the account, use these
   settings.

The advance account tracks the amount the employee still needs to account for
or return. When posting the clearing expense, Odoo uses the account shown on
the expense. If that field is empty, Odoo uses the expense account of the
product (or its category), then the default expense account of the company.

**Clearing journal**

1. Go to **Settings > Expenses > Accounting**.
2. Set **Default Clearing Journal** to a journal of type **Miscellaneous**.

Odoo proposes this journal when you post an expense against an advance. You
can select another **Miscellaneous** journal in the **Post Expenses** wizard.
If no default is configured, the first journal you select there becomes the
default. The initial advance is posted in a **Purchase** journal.

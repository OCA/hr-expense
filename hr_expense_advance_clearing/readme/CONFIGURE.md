**Employee advance account**

1. With **Show Full Accounting Features** enabled, go to **Invoicing → Vendors →
   Products**, remove the **Purchase** filter and search for **Employee
   Advance**. The module creates this product automatically. It does not show
   in **Expenses → Configuration → Expense Products**.
2. Open the product and go to **Accounting → Expense Account**. Select the
   account your company uses for employee advances.
3. Check that the account is of type **Current Assets** and has **Allow
   Reconciliation** enabled. If you need to create the account, use these
   settings.

The advance account tracks the amount the employee still needs to account for
or return. When approving the clearing expense, Odoo uses the account shown on
the expense. If that field is empty, Odoo uses the expense account of the
product (or its category), then the default expense account of the company.

**Clearing journal**

1. Go to **Settings → Expenses → Accounting**.
2. Set **Default Clearing Journal** to a journal of type **Miscellaneous**.

Approving an expense that clears an advance posts its journal entry in this
journal. Each company has its own setting. The advance itself is posted like
any other employee expense, in the **Employee Expense Journal**.

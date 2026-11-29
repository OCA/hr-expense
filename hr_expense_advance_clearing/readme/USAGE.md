**Create and pay an employee advance**

1. Go to **Expenses > My Expenses > My Advances** and click **New**.
2. Check the employee, enter the advance amount and leave **Paid By** set to
   **Employee (to reimburse)**. If you already know the expense category the
   employee will use, select it in **Clearing Product**. Odoo will fill in that
   category when you create the clearing expense.
3. Submit the advance for approval. Once approved, click **Post Journal
   Entries**, select a journal of type **Purchase** and confirm.
4. Odoo opens the receipt and the advance is now **Posted**. On the receipt,
   **Amount Due** shows how much the company owes the employee. Click **Pay**
   and register the payment in the bank or cash journal used to pay the
   employee.
5. Return to **My Advances** and check that the advance is **Paid**. If it
   shows **In Payment** (when the Accounting app is installed), reconcile the
   payment with the bank transaction first. **Clear Advance** and **Return
   Advance** are only available once the advance is **Paid**.

For example, after the company pays a 100 EUR advance, **Remaining to Clear**
on the advance still shows 100 EUR. The employee has received the money and
can now submit expenses against it or return the unused amount.

**Clear a paid advance**

You can create the clearing expense from either menu:

- **From My Advances:** Open a **Paid** advance with a positive **Remaining to
  Clear** balance and click **Clear Advance**. Odoo opens a new expense with
  the employee and the advance already selected. If you set a **Clearing
  Product** on the advance, Odoo also fills in the expense category.
- **From My Clearings:** Go to **Expenses > My Expenses > My Clearings** and
  click **New**. Select the employee, then select their advance in the **Clear
  Advance** field.

Once the expense is open:

1. Check the expense category and enter the full amount the employee spent.
   For example, if the employee received 100 EUR and spent 130 EUR, enter
   **130 EUR**.
2. Submit the expense for approval. Once approved, click **Post Journal
   Entries**.
3. In the **Post Expenses** wizard, confirm the proposed **Miscellaneous**
   journal or select another journal of that type. Post regular expenses and
   advance clearings separately.
4. Check the clearing expense to see whether the employee is owed a payment.
   Open the original advance to check **Remaining to Clear**.

Examples for a paid advance of 100 EUR:

| Expense amount | Result after posting | Next step |
|----|----|----|
| 100 EUR | The clearing expense is **Paid** and **Remaining to Clear** on the advance is zero. | The advance is fully cleared. |
| 130 EUR | **Remaining to Clear** is zero. The clearing expense shows **Amount to Pay** of 30 EUR. | Click **Pay** on the clearing expense and register the 30 EUR payment to the employee. The clearing expense then shows **Paid**. |
| 70 EUR | The clearing expense is **Paid**. **Remaining to Clear** on the advance is 30 EUR. | When the employee returns the 30 EUR, open the original advance and click **Return Advance**. |

**Record money returned by the employee**

1. When the employee returns unused funds, go to **My Advances** and open the
   original advance. It must be **Paid** and have a positive **Remaining to
   Clear** balance.
2. Click **Return Advance**. This button is only available to users with
   **Show Full Accounting Features**. In the payment wizard, select the bank or
   cash journal where the company received the money.
3. Enter the amount received and click **Create Payment**. The amount cannot
   exceed **Remaining to Clear**.
4. On the advance, click the **Return** smart button to view the incoming
   payment. After the employee returns the full outstanding amount,
   **Remaining to Clear** is zero.

import numpy as np
import prettytable

# 1. Setup global variables
friends = ["suki", "thens", "viya", "jimmy"]
expense_matrix = np.zeros((len(friends), len(friends)))
transaction_history = []  # Added: List to store transaction history log


# 2. Function to add expenses (Updated to support custom splits and descriptions)
def adding_expense(
    payer, beneficiaries, amt, description="Expense", custom_splits=None
):
    payer_idx = friends.index(payer)

    if custom_splits:
        # Custom Split Logic
        if sum(custom_splits.values()) != amt:
            print(
                f"Error: Sum of custom splits ({sum(custom_splits.values())}) must equal total amount ({amt})"
            )
            return

        for beneficiary, share in custom_splits.items():
            beneficiary_idx = friends.index(beneficiary)
            expense_matrix[payer_idx][beneficiary_idx] += share
            # Record in history
            transaction_history.append(
                (payer, beneficiary, share, description)
            )

    else:
        # Equal Split Logic
        share_per_person = amt / len(beneficiaries)
        for beneficiary in beneficiaries:
            beneficiary_idx = friends.index(beneficiary)
            expense_matrix[payer_idx][beneficiary_idx] += share_per_person
            # Record in history
            transaction_history.append(
                (payer, beneficiary, share_per_person, description)
            )


# Added: Function to display full transaction history log
def show_transaction_history():
    table = prettytable.PrettyTable()
    table.field_names = ["Payer", "Beneficiary", "Amount", "Description"]

    for payer, beneficiary, amount, desc in transaction_history:
        table.add_row([payer, beneficiary, f"{amount:.2f}", desc])

    print("\n--- TRANSACTION HISTORY LOG ---")
    print(table)


# 3. Function to calculate net balances
def calculating_expense():
    amt_paid = np.sum(expense_matrix, axis=1)
    amt_owe = np.sum(expense_matrix, axis=0)
    net_bal = amt_paid - amt_owe
    return net_bal


# 4. Function to display the settlement table
def display_exp():
    settlements = calculating_expense()
    table = prettytable.PrettyTable()
    table.field_names = ["friends", "settlements"]

    for i, friend in enumerate(friends):
        if settlements[i] > 0:
            table.add_row(
                [friend, f"amt to be received:{settlements[i]:.2f}"]
            )
        elif settlements[i] < 0:
            table.add_row(
                [friend, f"amt to be paid:{abs(settlements[i]):.2f}"]
            )
        else:
            table.add_row([friend, "settled"])

    print("\n--- NET BALANCES ---")
    print(table)


# 5. Function to suggest minimum settlement transactions
def suggest_payment():
    settlements = calculating_expense()

    debtors = [
        (friends[i], -amt) for i, amt in enumerate(settlements) if amt < 0
    ]
    creditors = [
        (friends[i], amt) for i, amt in enumerate(settlements) if amt > 0
    ]
    transactions = []

    while debtors and creditors:
        debtor, debt_amt = debtors.pop()
        creditor, crd_amt = creditors.pop()

        payment = min(debt_amt, crd_amt)
        transactions.append((debtor, creditor, payment))

        debt_amt -= payment
        crd_amt -= payment

        if debt_amt > 0:
            debtors.insert(0, (debtor, debt_amt))
        if crd_amt > 0:
            creditors.insert(0, (creditor, crd_amt))

    print("\nsuggested transaction:")
    if transactions:
        for debtor, creditor, amount in transactions:
            print(f"{debtor} should pay {amount:.2f} to {creditor}")
    else:
        print("no transaction suggestion...everything is sorted..")


# 6. Add expenses and execute

# Equal split example with description
adding_expense("suki", ["thens", "viya", "jimmy"], 1000, description="Dinner")

# Custom split example with description
# Total = 800 (suki: 200, viya: 300, jimmy: 300)
custom_shares = {"suki": 200, "viya": 300, "jimmy": 300}
adding_expense(
    "thens",
    ["suki", "viya", "jimmy"],
    800,
    description="Cab Ride",
    custom_splits=custom_shares,
)

# Run displays
show_transaction_history()
display_exp()
suggest_payment()

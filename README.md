# Google Pay Expense Sharing Application

A Python-based expense-sharing tool designed for school assignments. It tracks shared costs among friends, calculates net balances using `numpy` matrices, and determines the minimum transactions needed to settle debts.

## Features
* **Equal & Custom Splits:** Divide expenses equally or set exact unequal shares per person.
* **Transaction History Log:** Records descriptions (e.g., "Dinner", "Cab Ride") and individual payment records.
* **Net Balance Matrix:** Leverages NumPy matrices to calculate overall net balances.
* **Settlement Optimization:** Generates a minimal list of payments to clear all debts efficiently.

## Prerequisites & Installation
Make sure you have Python installed along with the required libraries:

```bash
pip install numpy prettytable

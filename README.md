# Campus Equipment Loan System

A small Python program for a campus store that lends equipment to students and staff.
The program has **six errors**. Some stop it with an error message; others give a wrong result without any message.

## Files

| File | Purpose |
|---|---|
| `equipment.py` | The classes. All the errors are in this file. |
| `check.py` | Run it to test `equipment.py`. Do not edit it. |
| `CHANGELOG.md` | History of versions. |

## How the program should work

**Equipment** (parent class)
- Has a name and a daily fee. The daily fee is private and must stay private.
- A new item is available. It is not available after it is borrowed.
- `loan_cost(days)` is the daily fee × the number of days.
- `count_items()` returns how many items have been created, of any type.

**Laptop** (child of Equipment)
- Has everything an Equipment item has, plus `ram`.

**Camera** (child of Equipment)
- Has everything an Equipment item has, plus `lens`.
- `loan_cost(days)` is the daily fee × the number of days, plus a fixed 5 OMR cleaning charge.
- Printing a camera shows its lens, for example: `Canon (4 OMR per day), Lens: 50mm`

**Member**
- Each member has their own list of borrowed items.

## How to test

Keep `equipment.py` and `check.py` in the same folder and run `check.py`.
Python 3 is enough; there is nothing to install.

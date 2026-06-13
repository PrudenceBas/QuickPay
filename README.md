# QuickPay Backend

Prudence Bassey - 201570439

Assignment 1 on Software Verification and Validation. It's a CLI app for the QuickPay e-wallet system.

## How to run

You need Python3 installed on mac, if you are using windows is jus python. Then just run:

```
python3 main.py
```

It will show a menu and you can pick what to do.

## Files

- `main.py` - runs the CLI and handles user input
- `engine.py` - all the business logic and  (account creation, deposits, transfers) 
- `validators.py` - input validation and error codes
- `storage.py` - stores user data in a dictionary (in-memory)

## How to use it

### Registering a user
Pick option 1, then enter a user id, name, email and age.
- Age has to be 18+ otherwise you get ERR_AGE_RESTRICTED
- Email needs a @ with a dot after it, otherwise ERR_INVALID_EMAIL

### Depositing
Pick option 2. Minimum deposit is $5, max is $5000.
Anything outside that range returns ERR_DEPOSIT_LIMIT.

### Transferring
Pick option 3. Enter the sender id, receiver id and amount.
The system adds a 1% fee on top - so if you send $100 the sender loses $101.
If the sender doesn't have enough it returns ERR_INSUFFICIENT_FUNDS and nothing changes.

## Sample run

```
QuickPay System

Options:
  1 - register
  2 - deposit
  3 - transfer
  4 - view account
  5 - list users
  0 - quit

choice: 1

[Register Account]
enter user id: prudy
enter full name: Prudence Bassey
enter email: prudeema@gmail.com
enter age: 26
  OK: {'success': True, 'user_id': 'prudy'}

choice: 2

[Deposit]
enter user id: prudy
amount to deposit: 2000
  OK: {'success': True, 'new_balance': 2000.0}

choice: 3

[Transfer]
sender user id: prudy
receiver user id: jane2
amount to transfer: 100
  OK: {'success': True, 'transferred': 100.0, 'fee_charged': 1.0, 'total_deducted': 101.0, 'sender_balance': 1899.0}
```
choice: 4

[view account]
'user_id': 'prudy', 'name': 'prudence bas', 'email': 'prudeema@gmail.com', 'age': 21, 'balance': 2500.0}

choice: 5

[list users]
[All Users]
  ola1 | ola akin | balance: 1000.0
  prud | prudence b | balance: 1990.0
  prudy | prudence bas | balance: 2500.0
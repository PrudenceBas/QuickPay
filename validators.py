# all the validation checks are here 
# error code constants from the assignment

ERR_AGE_RESTRICTED = "ERR_AGE_RESTRICTED"
ERR_INVALID_EMAIL = "ERR_INVALID_EMAIL"
ERR_DEPOSIT_LIMIT = "ERR_DEPOSIT_LIMIT"
ERR_INSUFFICIENT_FUNDS = "ERR_INSUFFICIENT_FUNDS"
ERR_USER_NOT_FOUND = "ERR_USER_NOT_FOUND"
ERR_DUPLICATE_USER = "ERR_DUPLICATE_USER"
ERR_INVALID_AMOUNT = "ERR_INVALID_AMOUNT"

MIN_DEPOSIT = 5.0
MAX_DEPOSIT = 5000.0
FEE_PERCENT = 0.01  # 1% fee on transfers


def check_age(age):
    # age validation
    if age < 18:
        return ERR_AGE_RESTRICTED
    return None


def check_email(email):
    # email validation
    at_count = email.count("@")
    if at_count != 1:
        return ERR_INVALID_EMAIL
    
    parts = email.split("@")
    domain = parts[1]
    if "." not in domain:
        return ERR_INVALID_EMAIL

    return None


def check_deposit(amount):
    # amount validation between $5 and $5000 only
    if amount < MIN_DEPOSIT or amount > MAX_DEPOSIT:
        return ERR_DEPOSIT_LIMIT
    return None


def check_transfer_funds(balance, amount):
    # amount validation for transfers
    if amount <= 0:
        return ERR_INVALID_AMOUNT
    
    fee = round(amount * FEE_PERCENT, 2)
    total_needed = amount + fee

    if balance < total_needed:
        return ERR_INSUFFICIENT_FUNDS
    
    return None

# It handles business logic and calls validation

import storage
import validators


def register_user(uid, name, email, age):
    # check if this user id is already taken
    if storage.user_exists(uid):
        return {"success": False, "error": validators.ERR_DUPLICATE_USER}

    age_check = validators.check_age(age)
    if age_check != None:
        return {"success": False, "error": age_check}

    email_check = validators.check_email(email)
    if email_check != None:
        return {"success": False, "error": email_check}

    # Save the user
    storage.save_user(uid, name, email, age)
    return {"success": True, "user_id": uid}


def deposit_funds(uid, amount):
    if not storage.user_exists(uid):
        return {"success": False, "error": validators.ERR_USER_NOT_FOUND}

    # Validate and return amount checks
    deposit_check = validators.check_deposit(amount)
    if deposit_check != None:
        return {"success": False, "error": deposit_check}

    old_balance = storage.get_balance(uid)
    new_bal = round(old_balance + amount, 2)
    storage.set_balance(uid, new_bal)

    return {"success": True, "new_balance": new_bal}


def transfer_funds(sender_id, receiver_id, amount):
    # Check both users actually exist.
    if not storage.user_exists(sender_id):
        return {"success": False, "error": validators.ERR_USER_NOT_FOUND}
    
    if not storage.user_exists(receiver_id):
        return {"success": False, "error": validators.ERR_USER_NOT_FOUND}

    if amount <= 0:
        return {"success": False, "error": validators.ERR_INVALID_AMOUNT}

    sender_bal = storage.get_balance(sender_id)

    funds_check = validators.check_transfer_funds(sender_bal, amount)
    if funds_check != None:
        return {"success": False, "error": funds_check}

    # Calculate the transfer fee.
    fee = round(amount * validators.FEE_PERCENT, 2)
    total_taken = round(amount + fee, 2)

    # Update both balances
    storage.set_balance(sender_id, round(sender_bal - total_taken, 2))
    storage.set_balance(receiver_id, round(storage.get_balance(receiver_id) + amount, 2))

    return {
        "success": True,
        "transferred": amount,
        "fee_charged": fee,
        "total_deducted": total_taken,
        "sender_balance": storage.get_balance(sender_id)
    }


def lookup_account(uid):
    user = storage.get_user(uid)
    if user is None:
        return {"success": False, "error": validators.ERR_USER_NOT_FOUND}
    return {"success": True, "account": user}

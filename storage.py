# this file just holds all the user data in memory

# all users are stored here
users_db = {}

def user_exists(uid):
    return uid in users_db

def save_user(uid, name, email, age):
    # defualt balance is 0
    users_db[uid] = {
        "user_id": uid,
        "name": name,
        "email": email,
        "age": age,
        "balance": 0.0
    }

def get_user(uid):
    if uid in users_db:
        return users_db[uid]
    return None

def get_balance(uid):
    if uid not in users_db:
        return None
    return users_db[uid]["balance"]

def set_balance(uid, amount):
    # just directly update the balance
    users_db[uid]["balance"] = round(amount, 2)

def get_all_users():
    return list(users_db.values())

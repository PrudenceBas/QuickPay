# entry point for the quickpay CLI
# just handles user input and calls the engine

import engine
import storage


def show_result(result):
    if result["success"] == True:
        print("  OK:", result)
    else:
        print("  FAILED:", result["error"])


def do_register():
    print("\n[Register Account]")
    uid = input("enter user id: ")
    name = input("enter full name: ")
    email = input("enter email: ")
    
    try:
        age = int(input("enter age: "))
    except:
        print("  age has to be a number")
        return

    res = engine.register_user(uid, name, email, age)
    show_result(res)


def do_deposit():
    print("\n[Deposit]")
    uid = input("enter user id: ")

    try:
        amt = float(input("amount to deposit: "))
    except:
        print("  please enter a valid number")
        return

    res = engine.deposit_funds(uid, amt)
    show_result(res)


def do_transfer():
    print("\n[Transfer]")
    sender = input("sender user id: ")
    receiver = input("receiver user id: ")

    try:
        amt = float(input("amount to transfer: "))
    except:
        print("  please enter a valid number")
        return

    res = engine.transfer_funds(sender, receiver, amt)
    show_result(res)


def do_view():
    print("\n[View Account]")
    uid = input("enter user id: ")
    res = engine.lookup_account(uid)
    show_result(res)


def do_list():
    print("\n[All Users]")
    all_users = storage.get_all_users()
    if len(all_users) == 0:
        print("  no users yet")
        return
    for u in all_users:
        print(f"  {u['user_id']} | {u['name']} | balance: {u['balance']}")


def main():
    print("QuickPay System")
    
    while True:
        print("\nOptions:")
        print("  1 - register")
        print("  2 - deposit")
        print("  3 - transfer")
        print("  4 - view account")
        print("  5 - list users")
        print("  0 - quit")

        choice = input("\nchoice: ").strip()

        if choice == "1":
            do_register()
        elif choice == "2":
            do_deposit()
        elif choice == "3":
            do_transfer()
        elif choice == "4":
            do_view()
        elif choice == "5":
            do_list()
        elif choice == "0":
            print("bye")
            break
        else:
            print("invalid option")


if __name__ == "__main__":
    main()

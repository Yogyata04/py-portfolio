class BalanceException(Exception):
    pass

def checkbalance():
    try:
        money = 20000
        withdraw = int(input("Enter amount to withdraw : "))
        bal = money - withdraw
        print("Remaining Balance is :", bal)
        if bal<=2000:
            raise BalanceException("Insufficient Amount in your account ")

    except BalanceException as obj:
        print(obj)

checkbalance()


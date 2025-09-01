class Bank:
    def getroi(self):
        return 10

class SBI(Bank):
    def getroi(self):
        return 8

class Axis(Bank):
    def getroi(self):
        return 9

ob = SBI()
print("Rate of Interest of SBI : ", ob.getroi())
ob1 = Bank()
s = SBI()
ob1 = s
print(ob1.getroi())


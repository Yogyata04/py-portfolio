
class number():
    MULTIPLIER=10

    def __init__(self,x,y):
        self.x=x
        self.y=y

    def add(self):
        return self.x+self.y

    def multiply(self,a):
        return self.MULTIPLIER*a

    @staticmethod
    def sub(b,c):
        return b-c

n = number(4, 3)

print("Addition of number :", n.add())
print("Multiplication of number :", n.multiply(10))
print("Subtraction of number :", n.sub(45, 23))




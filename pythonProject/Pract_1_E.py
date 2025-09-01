def As():
    n = int(input("Enter a number :"))
    sum1 = 0
    temp = n
    while n > 0 :
        digit = n % 10
        sum1 = sum1 + digit
        n = n // 10

    print("Sum of digit : ", sum1)
    if temp == sum1:
        print(sum1," is a Armstrong number")
    else:
        print(sum1, " is not Armstrong number")


def palindrome():
    n = int(input("Enter a number :"))
    rev = 0
    temp = n
    while n > 0:
        digit = n % 10
        rev = rev * 10 + digit
        n = n // 10

    print("Reverse of the number :", rev)
    if temp == rev:
        print(rev, " is a Palindrome")
    else:
        print(rev, " is not a Palindrome")


print("1.Armstrong \n2.Palindrome ")
ch = int(input("Enter your choice :"))
if ch == 1:
    print("Armstrong Number :")
    As()
elif ch == 2:
    print("Palindrome Number :")
    palindrome()
else :
    print("Please enter valid  option !!")






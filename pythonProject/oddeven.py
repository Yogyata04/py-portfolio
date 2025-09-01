n = int(input("Enter a number :"))
sum1 =0
pro = 1
if n%2==0 :
    while n>0:
        digit=n%10
        sum1=sum1+digit
        n=n//10
    print("The sum of digit of even number is : ", sum1)

else:
    while n>0:
        digit=n%10
        pro=pro*digit
        n=n//10
    print("The product of digit  of odd number is : ", pro)


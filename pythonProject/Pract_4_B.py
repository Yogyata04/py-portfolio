dic1 = {1: 10, 2: 20}
dic2 = {3: 30, 4: 40}
dic3 = {5: 50, 6: 60}
print("1st dictionary values :", dic1)
print("2nd dictionary values :", dic2)
print("3rd dictionary values :", dic3)

dic4 = {}
for i in (dic1, dic2, dic3):
    dic4.update(i)

print("\n4th dictionary values :", dic4)
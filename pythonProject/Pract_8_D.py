test_str = "Programming Subject :\n1) C Programming, 2) Java Programming,3) Python Programming"

test_sub = "Programming"

print("The original string is : " + test_str)
print("The substring to find : " + test_sub)
res = []

for i in range(len(test_str)):
    if test_str.startswith(test_sub, i):
        res.append(i)

print("The start indices of the substrings are : " + str(res))
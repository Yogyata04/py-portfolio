import operator
dic = {1: 12, 3: 14, 4: 23, 2: 11, 0: 45}
print("The Original dictionary is :", dic)
ascending = sorted(dic.items(), key = operator.itemgetter(0))
print('Dictionary in ascending order by value :', ascending)
descending = sorted(dic.items(), key = operator.itemgetter(0), reverse = True)
print('Dictionary in ascending order by value :', descending)

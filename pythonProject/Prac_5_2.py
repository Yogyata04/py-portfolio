def append1():
    f = open('read.txt','a')
    f.write('\nMaharashtra')
    f.writelines('\nUttarakhand')
    f.write('\nThanks')
    f.close()

def Rdata():
    f1 = open('read.txt','r')
    data=f1.read()
    print(data)
    f1.close()

append1()
Rdata()

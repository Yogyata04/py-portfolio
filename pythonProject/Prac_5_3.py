# Write a python program to read last n number of line
N=4
f=open('read.txt','r')
for line in (f.readlines() [-N:]):
    print(line,end='')


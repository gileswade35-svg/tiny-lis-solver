from bisect import bisect_left
import sys

def solve(a):
    t=[]
    for x in a:
        i=bisect_left(t,x)
        t[i:i+1]=[x]
    return len(t)

lis=solve
length_of_lis=solve

if __name__=='__main__':
    data=list(map(int,sys.stdin.read().split()))
    if data and data[0]==len(data)-1:
        data=data[1:]
    print(solve(data))

m=int(input())
ms=set(map(int,input().split()))
n=int(input())
ns=set(map(int,input().split()))
for i in sorted(ms^ns):
    print(i)
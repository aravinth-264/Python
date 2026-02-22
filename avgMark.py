n=int(input())
name=[]
m1=[]
m2=[]
m3=[]
marks=[]
avg=[]
for i in range(0,n):
    m=list(map(str,input().split()))
    name.append(m[0])
    m1.append(float(m[1]))
    m2.append(float(m[2]))
    m3.append(float(m[3]))
    marks.append(m1[i]+m2[i]+m3[i])
    avg.append(marks[i]/3)
Name=input()
for j in range(0,n):
    if(name[j]==Name):
        print(f"{avg[j]:.2f}")
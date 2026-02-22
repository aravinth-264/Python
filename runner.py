if __name__ == '__main__':
    n = int(input())
    arr = list(map(int, input().split()))
    max=-100
    for i in range(0,n):
        if arr[i]>max:
            max=arr[i]
    m=-100
    for j in range(n):
        if arr[j]>m and arr[j]!=max:
            m=arr[j]
    print(m)
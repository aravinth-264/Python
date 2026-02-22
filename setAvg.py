def average(array):
    a=set(array)
    avg=sum(a)/(len(a))
    return avg

if __name__ == '__main__':
    n = int(input())
    arr = list(map(int, input().split()))
    result = average(arr)
    print(result)

#Because a set automatically removes duplicates.
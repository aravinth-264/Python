def mutate_string(string, position, character):
    sl=list(s)
    sl[int(i)]=c
    ans=''.join(sl)
    return ans

if __name__ == '__main__':
    s = input()
    i, c = input().split()
    s_new = mutate_string(s, int(i), c)
    print(s_new)
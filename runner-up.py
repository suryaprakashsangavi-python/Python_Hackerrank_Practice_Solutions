#Find the Runner-up score!
if __name__ == '__main__':
    n = int(input())
    #arr = map(int, input().split())
    arrl = list(map(int, input().split()))
    arrl = list(set(arrl))
    arrl.sort()
    #print(arrl)
    print(arrl[-2])

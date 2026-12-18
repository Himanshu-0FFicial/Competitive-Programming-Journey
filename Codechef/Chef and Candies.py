t = int(input())

for i in range(t):
    x, y = map(int, input().split())
    if x<=y:
        print(0)
    else:
        a = x-y
        if a%4 == 0:

            print(a//4)
        else:
            print(a//4 + 1)
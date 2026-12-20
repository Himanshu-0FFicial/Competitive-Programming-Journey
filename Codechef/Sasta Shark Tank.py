t = int(input())
for _ in range(t):
    a, b = map(int, input().split())
    if 2 * a > b:
        print("FIRST")
    elif 2 * a < b:
        print("SECOND")
    else:
        print("ANY")
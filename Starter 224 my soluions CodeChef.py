# this is first problem soution 
# code by kai hiwatari
N, X, Y = map(int, input().split())

if N >= 2 * X and N >= 2 * Y:
    print("YES")
else:
    print("NO")

# below is 2nd problem solution
# code by kai Hiwatari
t = int(input())

for _ in range(t):
    n = int(input())
    arr = list(map(int, input().split()))

    max_streak = 0
    current = 0

    for x in arr:
        if x >= 1:
            current += 1
            if current > max_streak:
                max_streak = current
        else:
            current = 0

    print(max_streak)

# below is 3 problem solution 
# code by kai hiwatari
t = int(input())
for _ in range(t):
    n = int(input())
    s = input()
    count = {}
    for ch in s:
        c = ch.lower()
        if c in count:
            count[c] += 1
        else:
            count[c] = 1
    values = list(count.values())
    values.sort(reverse=True)
    if len(values) >= 2:
        ans = values[0] + values[1]
    else:
        ans = values[0]
    print(ans)

# below is 4 problem solution   
# code by kai hiwatari
t = int(input())
for _ in range(t):
    B, G, X, Y, N = map(int, input().split())
    min_rooms = (B + G + N - 1) // N
    max_rooms = min(B // X, G // Y)

    if min_rooms <= max_rooms:
        print(min_rooms)
    else:
        print(-1)

# below is 5 problem solution but this solution is wrong it passed only 1 test case and on 2nd test case i got wrong answer and other test cases were skipped
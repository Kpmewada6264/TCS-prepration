n= int(input())

current = 0

max_passanger = 0

for i in range(n):
    off, on = map(int, input().split())
    current -= off
    current += on
    max_passanger = max(max_passanger, current)

print(max_passanger)

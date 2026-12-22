n = int(input())
d = list(map(int, input().split()))
k = int(input())
unit = 1
fine = 0

for i in range(n):
    if d[i] > k:
        temp = ((d[i] - k)* unit)
        fine += temp 
print(fine)

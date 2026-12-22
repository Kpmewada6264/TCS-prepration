n= int(input())

choc = list(map(int, input().split()))

m = int(input())

mini = float("inf")

choc.sort()

for i in range(n-m+1):
    diff = choc[i+m-1] - choc[i]
    mini = min(mini, diff)

print(mini)

x = list(map(int, input().split()))

n = max(x)

actual_num = (n*(n+1))//2
sum_num = sum(x)

print(actual_num - sum_num)

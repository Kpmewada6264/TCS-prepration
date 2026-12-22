x = int(input())

min_digit = 9
max_digit = 0

digit = x % 10 

while x > 0 :
    min_digit = min(digit, min_digit)
    max_digit = max(digit, max_digit)
    x = x//10
print(max_digit)
print(min_digit)
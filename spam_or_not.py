str = input()
count=1
for char in range(1,len(str)):
    if str[char] == str[char-1]:
        count+=1
        if count == 3:
            print("spam")
            break
    else:
        count == 1

else:
    print("safe")
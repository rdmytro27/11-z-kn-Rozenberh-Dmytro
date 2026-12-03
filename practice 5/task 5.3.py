n = int(input())
result = n % 400 == 0 or (n % 4 == 0 and n % 100 != 0)
if result:
    print("YES")
else:
    print("NO")

weight = int(input())
tiket = input()
if tiket == "econom":
    limit = 20
else:
    limit = 30
if weight > limit:
    print((weight - limit) * 15)
else:
    print(0)

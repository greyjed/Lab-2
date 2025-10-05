n = int(input("Введіть трицифрове число: "))

a = n // 100
b = (n // 10) % 10
c = n % 10

mn = a
mx = a

if b < mn:
    mn = b
if b > mx:
    mx = b

if c < mn:
    mn = c
if c > mx:
    mx = c

if mn == mx:
    print(mn)
else:
    print(mx, "- максимальне число", mn, "- мінімальне число")


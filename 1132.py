x = int(input("digite um numero: "))
y = int(input("digite outro numero: "))

if x > y:
    x, y = y, x

soma = 0
while(x <= y):
    if (x % 13) != 0:
        soma += x
    x += 1

print("soma total", soma)
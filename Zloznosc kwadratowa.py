'''n = 3
for i in range(n):
    for i in range(n):
        print(i + 3)

for j in range(3):
    for j in range(n):
        print(j ** 1)'''

suma = 0
liczba = 127

while liczba > 0:
    suma += liczba % 10
    liczba //= 10

print(suma)

n = 3
s = 1
p = 1
for k in range(1, n + 1):
    s += p
    for i in range(1, k + 1):
        p = p * k
        print(k, i, s, p)



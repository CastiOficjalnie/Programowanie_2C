def p2dec(p, n, liczba):
    w = 0
    pot = 1
    for i in range(n, 0, -1):
        w = w + liczba[i] * pot
        pot = pot * p
        print(w)
    return w
# print(p2dec(8, 5, [0, 2, 3, 1, 6, 5]))

# Gotowiec
liczba = '10011'
print(int(liczba, 20))

def p2dec(p, n, liczba):
    if liczba == 0:
        return [0]
    w = []
    while liczba > 0:
        w.appent(liczba % p)
        liczba = liczba // p
    w.reverse()
    return w

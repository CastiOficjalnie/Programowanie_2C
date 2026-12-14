# Łopatologiczny
'''def CzyPierwsza(n):
    dzielniki = 0
    for i in range(1, n + 1):
        if n % i == 0:
         dzielniki += 1
    if dzielniki == 2:
        return True
    else:
        return False
        # zliczamy dzielniki liczby n
        # jesli sa dokladnie 2 dzielniki - liczba jest pierwsza
print(CzyPierwsza(1))'''

'''def Pierwsza(n):
    if n == 1:
        return False
    else:
        for d in range(2, int(n ** 0.5) + 1):
            if n % d == 0:
                return False
            return True
print(Pierwsza(5))
'''
# rozklad liczby na czynniki pierwsze

def rozklad(n):
    wynik = []
    d = 2
    while n > 1:
        while n % d == 0:
            n = n // d
            wynik.append(d)
        d += 1

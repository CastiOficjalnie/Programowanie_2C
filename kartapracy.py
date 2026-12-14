plik = open('dane_ulamki.txt')
dane = plik.readlines()
print(dane)

for i in range(len(dane)):
    dane[i] = [int(dane[i].split()[0]), int(dane[i].split()[1])]

# zadanie 1
[print(dane[i])]

min_licznik = 1
min_mianownik = 1
for v in dane:
    licznik = v[0]
    mianownik = v[1]
    if licznik < min_mianownik:
        min_licznik = licznik
        min_mianownik = mianownik
        elif
# Funkcja anonimowa Lambda

'''lista = [-2, 0, 4, 12, -5]
# x - kazdy elemeny tabliv do przerobienia
lista_kwadratowa = list(map(lambda x: x ** 2, lista))
print(lista_kwadratowa)'''

# 1.1
lista = [4, 10, 12, 9, 5]
potegi = [(x ** 1, x ** 2, x ** 3, x ** 4)for x  in lista]
potegi2 = [tuple([x ** i for i in range(1, 5)]) for x in lista]

# 1.2
potegi3 = list(map(lambda x: (x ** 1, x ** 2, x ** 3, x ** 4), lista))

# 1.3
lista_dat = ['20241101', '20231223', '20220711', '20230503']
lista_dat_slownik = list(map(lambda x: {'rok': int(x[0:4]), 'miesiąc': int(x[4:6]), 'dzien': int(x[6::])}, lista_dat))

# 2
'''class Galeria:
    def __init__(self, kraj, miasto, lokale):
        self.kraj = kraj
        self.miasto = miasto
        self.lokale = lokale

galeria1 = Galeria('PL', 'Gdańsk', [(10 , 8), (2, 10), (8, 6)])
galeria2 = Galeria('PL', 'Warszawa', [(10 , 8), (2, 10), (8, 6)])
galeria3 = Galeria('PL', 'Kraków', [(10 , 8), (2, 10), (8, 6)])


galerie =  [galeria1, galeria2, galeria3]

print(galeria1.miasto)
print(galeria1.lokale)
print(galeria1.lokale[1][0])


galerie = []
plik = open('galerie.txt')
dane = plik.readlines()

for x in dane:
    w = x.split()
    kraj = w[0]
    miasto = w[1]
    lokale = []
    for i in range(2, len(w), 2):
        dlugosc = int(w[i])
        szerokosc = int(w[i + 1])
        lokale.append((dlugosc, szerokosc))
    galeria = Galeria(kraj, miasto, lokale)
    galerie.append(galeria)

# 2.3
# zeby sortowac wzgledem wielu elementow trzeba umiescic je w krotce
galerie_sort_miasta = list(sorted(galerie, key = lambda x: (x.miasto, x.kraj)))
for g in galerie_sort_miasta:
    print(g.kraj, g.miasto, g.lokale)

# 2.4
galerie_sort_powierzchnie = list(sorted(galerie, key = lambda x: sum(l[0] * l[1] for l in x.lokale), reverse = True))

# 2.5
galerie_sort_dl_miasta = list(sorted(galerie, key = lambda x: len(x.miasto)))
for g in galerie_sort_dl_miasta:
    print(g.kraj, g.miasto, g.lokale)'''

#    3
plik = open('dane3.txt')
temperatury = plik.readlines()

for i in range(len(temperatury)):
    temperatury[i] = float(temperatury[i].split()[2]) #WAZNE MADRE

# 3.1
temperatur_sort = list(sorted(temperatury, reverse = True))
print(temperatur_sort)

# 3.2
plik = open('dane3.txt')
dane = plik.readlines()
dane_pogodowe = []

class DanePogodowe:
    def __init__(self, data, godzina, temperatura, opad):
        self.data = data
        self.godzina = godzina
        self.temperatura = temperatura
        self.opad = opad
        def __str__(self):
            return f'{self.data}, {self.godzina}, {self.temperatura}, {self.opad}'

    for i in range(len(dane)):
        w = dane[i].split()
        dane_pogodowe.append(DanePogodowe(w[0], w[1], float(w[2]), float(w[3])))
def szereguj_godziny(d):
    rok = int(d.split('.')[2])
    miesiac = int(d.split('.')[1])
    dzien = int(d.split('.')[0])
    return (rok, miesiac, dzien)


def szereguj_godziny(g):
    godzina = int(g.split(':')[0])
    minuta = int(g.split(':')[1])
    return (godzina, minuta)

dane_pogodowe_sort = list(sorted(dane_pogodowe, key = lambda x: x.szereguj_daty(x.data)))
# abs - wartosc bezwzgledna


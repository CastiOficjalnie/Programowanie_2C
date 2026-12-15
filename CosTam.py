from copy import deepcopy

'''liczba = 127
print(type(liczba))

lista = [3, 7, 8, 1, 9]
krotka = (3, 7, 8, 1, 9)
napis = 'matematyka'

lista2 = [(1, 2), (4, 5), (1, 2)]
print(set(lista2))
lista[3] = 9 #lista jest mutowalna
# krotka[3] = 9 krotka jest niemutowalna'''

# zadanie 2.2
liczba = 5
print(id(liczba))

# zadanie 2.3
krotka2 = (3, 11, 9, [6, 7, 1])
# print(id(krotka2))
krotka2[3].append(27)
# print(id(krotka2))

# zadanie 3.1
liczba3 = 5
liczba4 = 5
# print(liczba3 == liczba4)
# print(liczba3 is liczba4)
krotka3 = (3, 4, 5)
krotka4 = (3, 4, 5)
# print(krotka4 is krotka3)
# jezeli utworzymy 2 obiekty niemutowalne o
# takiej samej zawartosci sa identyczne
# oraz rowne

lista4 = [5, 9, 11, 4, 9]
'''lista5 = lista4
print(lista4 is lista5)'''

lista5 = lista4.copy()
print(lista4 is lista5)
print(lista4 == lista5)

lista6 = [[1, 2, 3], [4, 5, 6]]
lista7 = deepcopy(lista6)
lista7.append([7, 8, 9])
print(lista7)
print(lista6)

lista7[0][1] = 5
print(lista7)
print(lista6)














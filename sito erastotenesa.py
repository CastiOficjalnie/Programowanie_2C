zakres = 100
sito = [True] * (zakres + 1)
sito[0] = False
sito[1] = False

for i in range(2, len(sito)):
    if sito[i]:
        for j in range(2 * i, len(sito), i):
            sito[j] = False
# sprawdzanie danej liczby
print(sito[20])
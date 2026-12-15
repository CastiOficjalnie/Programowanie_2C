def pole_prostokata(a, b):
    return a * b

funkcja = pole_prostokata# funkcka i pole prostokata to ten sam obiekt
print(pole_prostokata(2, 3))
print(funkcja(2, 3))

def dodaj_wektory(v, u):
    return [v[0] + u[0], v[1] + u[1]]

def odejmij_wektory(v, u):
    return [v[0] - u[0], v[1] - u[1]]

def pomnoz_wektory(v, u):
    return v[0] * u[0] + v[1] * u[1]

def operacja(dzialanie, u, v):
    return dzialanie(u, v)






print(operacja(dodaj_wektory, [6, 7], [8, 9]))
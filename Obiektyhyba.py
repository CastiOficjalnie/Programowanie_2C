class CzlowiekRozumny:
    l_ludzi = 1
    def __init__(self, plec, imie, nazwisko, wiek):
        global l_ludzi
        self.imie = imie
        self.nazwisko = nazwisko
        self.wiek = wiek
        self.plec = plec
        CzlowiekRozumny.l_ludzi += 1
    def PostarzSie(self, OIle):
        self.wiek += OIle
    def ZmienImie(self, nowe):
        self.imie = nowe
    def PokazInfo(self):
        print(czlowiek1.plec, czlowiek1.imie, czlowiek1.nazwisko, czlowiek1.wiek)
czlowiek1 = CzlowiekRozumny('k', 'Zofia', 'meow', 30)
czlowiek2 = CzlowiekRozumny('k', 'Zofia', 'meow', 30)
czlowiek3 = CzlowiekRozumny('k', 'Zofia', 'meow', 30)
print(CzlowiekRozumny.l_ludzi)
czlowiek1.PokazInfo()
czlowiek1.PostarzSie(10)
czlowiek1.PokazInfo()
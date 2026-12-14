from czlowiek import Czlowiek

class Nauczyciel(Czlowiek):
    def __init__(self, imie, nazwisko, wiek, stopien_awansu, staz_pracy, egzaminator_cke, przedmioty):
#         konstruktor klasy nadrzednej
        super().__init__(imie, nazwisko, wiek)
        self.stopien_awansu = stopien_awansu
        self.staz_pracy = staz_pracy
        self.egzaminator_cke = egzaminator_cke
        self.przedmioty = przedmioty
    def przedstaw_sie(self):
        super().przedstaw_sie()
        print(f'awans: {self.stopien_awansu}, staż: {self.staz_pracy}, cke: {self.egzaminator_cke}, przedmioty: {self.przedmioty}')
    def eq(self, other):
        if vars(self) == vars(other):
            return vars(self) == vars(other)

n1 = Nauczyciel('Tomasz', 'Diddy', 34, 'mianowany', 8, False, ['fizyka', 'matematyka', 'informatyka'])
n2 = Nauczyciel('Tomasz', 'Diddy', 34, 'mianowany', 8, False, ['fizyka', 'matematyka', 'informatyka'])
n3 = Nauczyciel('Tomasz', 'Diddy', 34, 'mianowany', 8, False, ['fizyka', 'matematyka', 'informatyka'])
n1.przedstaw_sie()
print(n2.eq(n3))
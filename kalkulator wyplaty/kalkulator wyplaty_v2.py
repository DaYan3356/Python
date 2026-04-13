#obliczamy wypłate hehe

#Imie
imie = input("""Hej, obliczymy dzisiaj ile zarobiłeś :) 
Ale na początek napisz mi jak masz na imię: """)
print(f'Dobrze Cię widzieć {imie}!\nTeraz zajmiemy sie obliczeniem kaski :P')

#Ilosc godzin
przepracowane_godziny = input('Napisz mi teraz ile godzin przerobiłeś w tym miesiącu:')
przepracowane_godziny = int(przepracowane_godziny)
if not isinstance(przepracowane_godziny, (int, float)):
      print('Wprowadz poprawny format godzin')
if przepracowane_godziny < 160:
      print('Marek na tym samym stanowisku w tym miesiącu przepracował znacznie więcej godzin...')
elif przepracowane_godziny == 160:
      print('Wzorowy z Ciebie pracownik. Ale czy to dobrze?...')
elif przepracowane_godziny > 160:
      print('Shareholderzy dziękują ci za Twoją pracę. Spisałeś się :D')

#czy senior
czy_senior = input(f"""Dobra, a teraz powiedz mi - masz bonus stazowy? Tak lub Nie
""").lower()

#Funckja liczenia wyplaty
def oblicz_wyplate(godziny, stawka=50, bonus_staz=0, nadgodziny_mnoznik=1.5, senior=False):
      if godziny <= 160:
            wypłata = godziny * stawka
      if godziny > 160:
            wypłata = (godziny * stawka) + ((godziny - 160) * stawka * nadgodziny_mnoznik)
      wypłata = wypłata + (wypłata * bonus_staz/100)
            
      return wypłata

#podliczanie wyplaty
def finalna_wyplata(godziny, stawka=50):
      if czy_senior == 'tak':
            return oblicz_wyplate(godziny, stawka=stawka+10, senior=True)
      if czy_senior == 'nie':
            return oblicz_wyplate(godziny, stawka=stawka)

#print print print
print(f'O to Twoja wypłata w tym miesiącu: {finalna_wyplata(przepracowane_godziny)}')

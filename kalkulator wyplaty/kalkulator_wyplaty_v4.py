#obliczamy wypłate hehe

import os
import time

#Funckja liczenia wyplaty
def oblicz_wyplate(godziny, stawka=50, bonus_staz=0, nadgodziny_mnoznik=1.5, senior=False):
      if godziny <= 160:
            wypłata = godziny * stawka
      else:
            wypłata = (godziny * stawka) + ((godziny - 160) * stawka * nadgodziny_mnoznik)
      wypłata = wypłata + (wypłata * bonus_staz/100)
                  
      return wypłata

def finalna_wyplata(godziny, stawka=50):
      if czy_senior == 'tak':
            return oblicz_wyplate(godziny, stawka=stawka+10, senior=True)
      if czy_senior == 'nie':
            return oblicz_wyplate(godziny, stawka=stawka)
      
def wyczysc_terminal():
      time.sleep(3)
      os.system('clear')

Licznik = 0

while True:
#czysci terminal
    wyczysc_terminal()
#Imię
    if Licznik == 0:
        cofnij = 'cofnij'
        czy_wyplata = input('Hej słodziaku! Co Cię do nas dzisiaj sprowadza? :D ').lower()
        if czy_wyplata != 'wypłata' and czy_wyplata != 'wyplata':
            print('Przepraszam Cię, ale jeszcze tego nie potrafie! Skontaktuj się z naszymi konsultantami')
            continue

        else:
            imie = input("""
O nie, uzytkownik chce pieniądze...
        
Ale na początek napisz mi jak masz na imię: """)
                  
            print(f"""
{imie} chce wyjąć cenne pieniędze Shareholderów! 
 
Przetwarzam wniosek.
""")             
    elif Licznik >= 1:
        imie = input(f"""Następny uzytkownik... Proszę podać imię:
""")
        
#przetwarza wniosek
    for kropka in range(1, 5):
        print('.', flush=True)
        time.sleep(1)

#Ilosc godzin
    przepracowane_godziny = input("""
Wniosek przyjęty. Napisz mi ile godzin przepracował()ś w tym miesiącu:
""")
    przepracowane_godziny = int(przepracowane_godziny)
    if not isinstance(przepracowane_godziny, (int, float)):
        print('Wprowadz poprawny format godzin')
    if przepracowane_godziny < 160:
        print('Marek na tym samym stanowisku w tym miesiącu przepracował znacznie więcej godzin...')
    elif przepracowane_godziny == 160:
        print('Wzorowy z Ciebie pracownik. Ale czy to dobrze?...')
    elif przepracowane_godziny > 160:
        print('Shareholderzy dziękują ci za Twoją pracę. Spisał()ś się :D')


    czy_senior = input(f"""
Ale, dobra... teraz powiedz mi - masz bonus stazowy? Tak lub Nie
""").lower()

    for kropka in range(0, 6):
            print('.',flush=True)
            time.sleep(1)

            if kropka == 0:
                  print('Obliczam wypłatę...')
            if kropka == 2:
                  print('licze... brr...')
            elif kropka == 4:
                  print('juz prawie...')
            elif kropka == 5:
                  time.sleep(2)

    print(f'To Twoja wypłata w tym miesiącu: {finalna_wyplata(przepracowane_godziny)}zł')
    input("""
                                               Naciśnij "Enter" aby kontynuować""")
    Licznik += 1

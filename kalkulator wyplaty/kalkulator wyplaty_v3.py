#obliczamy wypłate hehe

#Funckja liczenia wyplaty
def oblicz_wyplate(godziny, stawka=50, bonus_staz=0, nadgodziny_mnoznik=1.5, senior=False):
      if godziny <= 160:
            wypłata = godziny * stawka
      if godziny > 160:
            wypłata = (godziny * stawka) + ((godziny - 160) * stawka * nadgodziny_mnoznik)
      wypłata = wypłata + (wypłata * bonus_staz/100)
                  
      return wypłata

def finalna_wyplata(godziny, stawka=50):
      if czy_senior == 'tak':
            return oblicz_wyplate(godziny, stawka=stawka+10, senior=True)
      if czy_senior == 'nie':
            return oblicz_wyplate(godziny, stawka=stawka)
      
def wyczysc_terminal():
      time.sleep(5)
      os.system('clear')

import os
import time

Licznik = 0

while True:
#czysci terminal
      wyczysc_terminal()
#Imię
      czy_wyplata = input('Hej słodziaku! Co Cię do nas dzisiaj sprowadza? :D ').lower()
      if Licznik == 0:
            if czy_wyplata != 'wypłata':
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
                  for kropka in range(1, 5):
                        print('.', flush=True)
                        time.sleep(1)
                  
      else:
            imie = input(f"""Następny uzytkownik... Proszę podać imię: """)

      #Ilosc godzin
      przepracowane_godziny = input("""
Wniosek przyjęty. Napisz mi ile godzin przepracowałeś w tym miesiącu:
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
Ale, dobra... a teraz powiedz mi - masz bonus stazowy? Tak lub Nie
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
      Licznik += 1
zbrojownia = (('Miecz', 650), ('Hełm', 700), ('Rękawice', 860), ('Tarcza', 650), ('Włócznia', 450))
plecak = []
budzet = 2000

def koszt_itema(kasa):
    obliczenia = budzet - kasa
    return obliczenia

while True:
    co_zbrojownia = input('Drogi poszukiwaczu przygód, czy chcesz zobaczyc co oferuje zbrojownia przed wyruszeniem w wyprawe?\nY/N:\n').lower()
    if co_zbrojownia == 'n':
        print('To sie wal, ELO')
        break
    if co_zbrojownia == 'y':
        for itemy in range(len(zbrojownia)):
            numer = itemy + 1
            item = zbrojownia[itemy]
            print(f'{numer}. {item}')
    pierwszy_item = input("""
Powiedz mi, tak miedzy Bogiem a prawdą, który itemek Ci się podoba?
Ten na pierwszym miejscu? Na drugim albo trzecim? A moze ten na czwartym lub piątym? Aby zakupić napisz 1, 2, 3, 4 albo 5
""")
    while True:
        for i in pierwszy_item:
            przedmiot = zbrojownia[int(i)-1]
            sakiewka = koszt_itema(zbrojownia[int(i)-1][1])
            czy_pewien = input(f'Jesteś pewien, ze chcesz zakupic ten przedmiot: {przedmiot}? Po tym zakupie zostanie Ci: {sakiewka} Y/N\n').lower()
            if czy_pewien == 'y':
                print('Gratulacje, udało Ci się kupić itemek')
                dodaj_plecak = plecak.append(zbrojownia[int(i)-1])

            elif czy_pewien == 'n':
                print(f'Anulowano sprzedaz. Aby kupić inny itemek podaj jego numer')
                nowy_numer = input('')
                pierwszy_item = nowy_numer
                break
            else:
                print('Sorry, ale nie tutaj takie rzeczy TAK LUB NIE MATE')
        
            drugi_item = input(f'aktualnie posiadasz {plecak} Czy chciałbyś zakupić coś jeszcze? Napisz numer itemka lub cofnij:\n')
            if drugi_item == 'cofnij':
                exit('Gratulacje, jestes gotowy aby wyruszyc w podroz')
                break
            else:
                pierwszy_item = drugi_item          


                
        




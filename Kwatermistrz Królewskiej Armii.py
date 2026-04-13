zbrojownia = (('Miecz', 650), ('Hełm', 700), ('Rękawice', 860), ('Tarcza', 650), ('Włócznia', 450))
plecak = []
budzet = 2000

def pokaz_zbrojownie(oferta):
    print('Fenomenalnie! O to lista dostępnych przedmiotów:\n')
    oferta[0:5]
    return oferta

def czy_mnie_stac(kasa):
    sakiewka = budzet - kasa
    if sakiewka < 0:
        print('Niestety, ale nie stac Cię na ten produkt')
    else:
        return(f'Gratuluje, stać, Cię na ten przedmiot\nCięzar Twojej sakiewki po zakupie będzie wynosił: {sakiewka} G\n')

def zakup_itemu(item, kasa):
    przedmiot = zbrojownia[item]
    plecak.append(zbrojownia[item])
    kasa = budzet - kasa
    print(f'Gratulacje, udało Ci się zakupić {przedmiot}. Aktualnie w sakiewce masz: {kasa}G')
    return kasa
    
    

while True:
    co_zbrojownia = input('Drogi poszukiwaczu przygód, czy chcesz zobaczyc co oferuje zbrojownia przed wyruszeniem w wyprawe?\nY/N:\n').lower()
    if co_zbrojownia == 'n':
        print('To sie wal, ELO')
        break
    if co_zbrojownia == 'y':
        print(pokaz_zbrojownie(zbrojownia))
    
    pierwszy_item = int(input("""
Powiedz mi, tak miedzy Bogiem a prawdą, który itemek Ci się podoba?
Ten na pierwszym miejscu? Na drugim albo trzecim? A moze ten na czwartym lub piątym? Aby zakupić napisz 1, 2, 3, 4 albo 5
"""))
    while True:
        czy_pewien = input('Jesteś pewien, ze chcesz kupić ten przedmiot? Y/N\n').lower()
        if czy_pewien == "n":
            input('Anulowano sprzedaz. Czy chcesz kupić coś innego?\nNapisz numer itemka:')
        if czy_pewien == 'y':
            if pierwszy_item == 1:
                print(zakup_itemu(0, zbrojownia[0][1]))
            if pierwszy_item == 2:
                print(zakup_itemu(1, zbrojownia[1][1]))
            if pierwszy_item == 3:
                print(zakup_itemu(2, zbrojownia[2][1]))
            if pierwszy_item == 4:
                print(zakup_itemu(3, zbrojownia[3][1]))
            if pierwszy_item == 5:
                print(zakup_itemu(4, zbrojownia[4][1]))
   
        print(f'Aktualnie w plecaku masz {plecak}')

        cos_innego = input('Chcesz kupic coś jeszcze? Y/N\n').lower()
        if cos_innego == 'y':
            drugi_item = input('Napisz numer itema, który chesz zakupic:\n')

        if cos_innego == 'n':
            print('Spoko, to lecimy dalej')
            break


for x in range(int(zbrojownia)):
    for x in 
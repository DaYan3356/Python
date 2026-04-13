zbrojownia = (('Miecz', 650), ('Hełm', 700), ('Rękawice', 860), ('Tarcza', 650), ('Włócznia', 450))
plecak = []
portfel = 2000  # Zmienna, którą będziemy nadpisywać

print("--- WITAJ W ZBROJOWNI ---")

while True:
    # 1. POKAZYWANIE OFERTY
    for i in range(len(zbrojownia)):
        print(f"{i+1}. {zbrojownia[i][0]} - {zbrojownia[i][1]}G")
    
    # 2. WYBÓR
    wybor = input(f"\nMasz {portfel}G. Podaj numer przedmiotu lub 'koniec': ").lower()
    
    if wybor == 'koniec':
        break

    # Zamiana tekstu na numer i sprawdzenie czy jest w bazie
    indeks = int(wybor) - 1
    nazwa = zbrojownia[indeks][0]
    cena = zbrojownia[indeks][1]

    # 3. LOGIKA ZAKUPU (Krótka i prosta)
    if portfel >= cena:
        portfel -= cena # TU AKTUALIZUJEMY BUDŻET!
        plecak.append(nazwa)
        print(f"Kupiono: {nazwa}. Zostało: {portfel}G")
    else:
        print("Nie masz tyle kasy, biedaku!")

print(f"Wyruszasz w drogę z: {plecak}")
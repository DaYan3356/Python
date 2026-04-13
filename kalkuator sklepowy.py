#kalkulator sklepowy

def oblicz_cene(kwota, podatek=0.23, rabat=0):
    if not isinstance(kwota, (int, float)):
        return ('Gimme the number, bruh')
    
    cena_z_podatkiem = kwota * (1 + podatek)
    cena_koncowa = cena_z_podatkiem - (cena_z_podatkiem * rabat/100)
    return cena_koncowa

def cena_brutto(kwota):
    return oblicz_cene(kwota)
def cena_promocyjna(kwota, wartosc_rabatu):
    return oblicz_cene(kwota, rabat=wartosc_rabatu)

print(cena_brutto(1000))
print(cena_brutto('1000'))
print(cena_promocyjna(1000, 50))

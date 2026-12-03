print("Suurim arv")  # parandasin jutumärgid, olid ' ja "
try:  # kaitse teksti sisestamise vastu
    a = float(input("Sisesta 1. arv => "))  # lisasin float
    b = float(input("Sisesta 2. arv => "))  # lisasin puuduva sulu
    c = float(input("Sisesta 3. arv => "))

    if a >= b and a >= c:  # lisasin koolon ja panin or asemel and
        print("Suurim on", a)
    elif b >= a and b >= c:
        print("Suurim on", b)
    else:
        print("Suurim on", c)  # lisasin taande
except ValueError:
    print("Vigane sisend! Sisesta arv.")

print()
print("Valuutavahetus")
try:
    summa = float(input("Sisesta summa eurodes => "))
    valuuta = input("Sisesta valuuta (USD/GBP) => ").upper()  # upper et usd ka töötaks

    if valuuta == "USD":  # enne oli and, üks sõna ei saa olla kaks asja
        print("Saad", round(summa * 1.08, 2), "USD")  # + asemel *
    elif valuuta == "GBP":  # = asemel ==
        print("Saad", round(summa * 0.85, 2), "GBP")
    else:
        print("Tundmatu valuuta")
except ValueError:
    print("Vigane sisend! Sisesta arv.")

print()
print("Jõusaali kuutasu")
try:
    vanus = int(input("Sisesta vanus => "))
    tudeng = input("Kas oled tudeng (jah/ei)? => ").lower()

    if vanus < 16:  # =< oli vale märk
        print("Alla 16-aastased jõusaali ei pääse")
    elif vanus >= 65:  # tõstsin ettepoole et jõuaks kohale
        print("Kuutasu: 20 €")
    elif tudeng == "jah":  # else if asemel elif ja ettepoole
        print("Kuutasu: 25 €")
    else:  # lisasin puuduva koolon
        print("Kuutasu: 40 €")  # lisasin puuduva sulu
except ValueError:
    print("Vigane sisend! Sisesta täisarv.")

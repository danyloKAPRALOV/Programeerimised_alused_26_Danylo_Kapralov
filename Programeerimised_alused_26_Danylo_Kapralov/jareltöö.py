# Variant 6

while True:
    print("\nVali programm:")
    print("1 - Suurim arv")
    print("2 - Valuutavahetus")
    print("3 - Jõusaali kuutasu")
    print("4 - Välju")

    valik = input("Sisesta valik (1-4) => ").strip()

    # 1. osa - Suurim arv
    if valik == "1":
        print("Suurim arv")
        try:
            a = float(input("Sisesta 1. arv => "))
            b = float(input("Sisesta 2. arv => "))
            c = float(input("Sisesta 3. arv => "))

            suurim = max(a, b, c)
            vahim = min(a, b, c)

            print("Suurim on", suurim)
            print("Vähim on", vahim)
        except ValueError:
            print("Vigane sisend! Sisesta arv.")

    # 2. osa - Valuutavahetus
    elif valik == "2":
        print("Valuutavahetus")
        try:
            summa = float(input("Sisesta summa eurodes => "))
            if summa <= 0:
                print("Summa peab olema suurem kui 0.")
            else:
                valuuta = input("Sisesta valuuta (USD/GBP) => ").strip().upper()
                if valuuta == "USD":
                    print("Saad", round(summa * 1.08, 2), "USD")
                elif valuuta == "GBP":
                    print("Saad", round(summa * 0.85, 2), "GBP")
                else:
                    print("Tundmatu valuuta")
        except ValueError:
            print("Vigane sisend! Sisesta arv.")

    # 3. osa - Jõusaali kuutasu
    elif valik == "3":
        print("Jõusaali kuutasu")
        try:
            vanus = int(input("Sisesta vanus => "))
            if vanus < 0:
                print("Vigane vanus")
            elif vanus < 16:
                print("Alla 16-aastased jõusaali ei pääse")
            elif vanus >= 65:
                print("Kuutasu: 20 €")
            else:
                tudeng = input("Kas oled tudeng (jah/ei)? => ").strip().lower()
                if tudeng == "jah":
                    print("Kuutasu: 25 €")
                elif tudeng == "ei":
                    print("Kuutasu: 40 €")
                else:
                    print("Vigane vastus! Sisesta 'jah' või 'ei'.")
        except ValueError:
            print("Vigane sisend! Sisesta täisarv.")

    # 4. osa - Väljumine
    elif valik == "4":
        print("Programm lõpetatud. Head aega!")
        break

    else:
        print("Vigane valik! Vali number 1 kuni 4.")

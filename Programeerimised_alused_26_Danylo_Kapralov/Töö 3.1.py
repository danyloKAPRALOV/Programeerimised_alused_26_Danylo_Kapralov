import random

while True:
    print("\nVali tegevus")
    print("1 - täisarvude arv")
    print("2 - summa 1 kuni A")
    print("3 - positiivsete korrutis")
    print("4 - ruudud 10 kuni 20")
    print("5 - negatiivsete summa")
    print("6 - negatiivsed positiivsed nullid")
    print("7 - K-ga jaguvad arvud")
    print("8 - tollid ja sentimeetrid")
    print("9 - panga intress")
    print("10 - paaride suurem arv")
    print("11 - kahekohalised paaritud")
    print("12 - niidukite brigaad")
    print("0 - Välju")

    valik = input("Vali tegevus => ").strip()

    if valik == "0":
        break

    # Ülesanne 1
    # Sisestatakse 15 arvu. Määrata, mitu neist on täisarvud.
    elif valik == "1":
        # Variant 1: for-tsükkel
        taisarvude_arv = 0
        for i in range(15):
            try:
                arv = float(input(f"{i+1}. arv: "))
                if arv.is_integer():
                    taisarvude_arv += 1
            except ValueError:
                print("Palun sisestage arv.")
        print(f"Täisarve oli kokku: {taisarvude_arv}")

        # Variant 2: while-tsükkel
        taisarvude_arv = 0
        i = 0
        while i < 15:
            try:
                arv = float(input(f"{i+1}. arv: "))
                if arv.is_integer():
                    taisarvude_arv += 1
                i += 1  # suurendan ainult õige sisestuse korral
            except ValueError:
                print("Palun sisestage arv.")
        print(f"Täisarve oli kokku: {taisarvude_arv}")

        # Variant 3: while True ja break
        taisarvude_arv = 0
        i = 0
        while True:
            try:
                arv = float(input(f"{i+1}. arv: "))
                if arv.is_integer():
                    taisarvude_arv += 1
                i += 1
                if i == 15:
                    break
            except ValueError:
                print("Palun sisestage arv.")
        print(f"Täisarve oli kokku: {taisarvude_arv}")

    # Ülesanne 2
    # Küsi kasutajalt arv A ja leia kõigi naturaalarvude summa vahemikus 1 kuni A.
    elif valik == "2":
        try:
            A = int(input("Sisesta arv A: "))
            summa = 0
            for i in range(1, A + 1):
                summa += i
            print(f"Summa vahemikus 1 kuni {A} on {summa}")
        except ValueError:
            print("Palun sisestage täisarv.")

    # Ülesanne 3
    # Sisestatakse 8 arvu. Leida nende korrutis (ainult positiivsete arvude puhul).
    elif valik == "3":
        korrutis = 1
        on_positiivseid = False
        for i in range(8):
            try:
                arv = float(input(f"{i + 1}. arv: "))
                if arv > 0:
                    korrutis *= arv
                    on_positiivseid = True
            except ValueError:
                print("Palun sisestage arv.")

        if on_positiivseid:
            print(f"Positiivsete arvude korrutis on {korrutis}.")
        else:
            print("Positiivseid arve ei sisestatud.")

    # Ülesanne 4
    # Koosta programm, mis väljastab ekraanile arvude ruudud vahemikus 10 kuni 20.
    elif valik == "4":
        for i in range(10, 21):
            print(f"{i}^2 = {i**2}")

        # while-tsükliga
        i = 10
        while i <= 20:
            print(f"{i}^2 = {i**2}")
            i += 1

    # Ülesanne 5
    # Koosta programm, mis arvutab ainult negatiivsete arvude summa N sisestatud arvu seast.
    # N väärtus sisestatakse klaviatuurilt.
    elif valik == "5":
        try:
            N = int(input("Sisesta arvude kogus N: "))
            negatiivsete_summa = 0
            for i in range(N):
                try:
                    arv = float(input(f"{i + 1}. arv: "))
                    if arv < 0:
                        negatiivsete_summa += arv
                except ValueError:
                    print("Palun sisestage arv.")
            print(f"Negatiivsete arvude summa on: {negatiivsete_summa}")
        except ValueError:
            print("Palun sisestage täisarv.")

    # Ülesanne 6
    # Klaviatuurilt sisestatakse N arvu. Määra negatiivsete, positiivsete ja nullide arv.
    # (N väärtus sisestatakse klaviatuurilt.)
    elif valik == "6":
        try:
            n = int(input("Mitu arvu soovid sisestada (N)? "))
            negatiivsed = 0
            positiivsed = 0
            nullid = 0

            for i in range(n):
                arv = float(input(f"Sisesta {i + 1}. arv: "))
                if arv < 0:
                    negatiivsed += 1
                elif arv > 0:
                    positiivsed += 1
                else:
                    nullid += 1

            print(f"Negatiivseid arve: {negatiivsed}")
            print(f"Positiivseid arve: {positiivsed}")
            print(f"Nulle: {nullid}")
        except ValueError:
            print("Palun sisestage korrektne arv.")

    # Ülesanne 7
    # Väljastada ekraanile arvud, mis on K-ga jaguvad vahemikust [A, B].
    elif valik == "7":
        try:
            a = int(input("Sisesta vahemiku algus (A): "))
            b = int(input("Sisesta vahemiku lõpp (B): "))
            k = int(input("Sisesta jagaja (K): "))
            if k == 0:  # lisasin kuna nulliga ei saa jagada
                print("K ei tohi olla 0")
            else:
                print(f"Arvud vahemikus [{a}, {b}], mis jaguvad arvuga {k}:")
                for arv in range(a, b + 1):
                    if arv % k == 0:
                        print(arv)
        except ValueError:  # lisasin try et tekst ei jooksutaks kokku
            print("Palun sisestage täisarv.")

    # Ülesanne 8
    # Koosta programm, mis prindib tollide ja sentimeetrite teisendustabeli
    # (1 toll = 2,5 cm) väärtuste jaoks 1 kuni 20 tolli.
    elif valik == "8":
        print("for-tsükkel")
        print("Tollid | Sentimeetrid")
        print("-" * 20)
        for toll in range(1, 21):
            print(f"{toll:<6} | {toll * 2.5}")

        print("while-tsükkel")
        print("Tollid | Sentimeetrid")
        print("-" * 20)
        toll = 1
        while toll <= 20:
            print(f"{toll:<6} | {toll * 2.5}")
            toll += 1

        print("while True ja break")
        print("Tollid | Sentimeetrid")
        print("-" * 20)
        toll = 1
        while True:
            if toll > 20:  # lõpetab kui jõuab 20-st üle
                break
            print(f"{toll:<6} | {toll * 2.5}")
            toll += 1

    # Ülesanne 9
    # Panka pandi S eurot 3% intressiga. Määrata, kui suureks summa muutub N aasta järel.
    elif valik == "9":
        try:
            s = float(input("Sisesta algne summa (S) eurodes: "))
            n = int(input("Sisesta aastate arv (N): "))

            summa = s  # algsumma jääb alles et järgmised tsüklid algaksid uuesti
            for aasta in range(n):
                summa = summa * 1.03  # iga aasta 3% juurde
            print(f"for: {summa:.2f} eurot")

            summa = s
            aasta = 0
            while aasta < n:
                summa = summa * 1.03
                aasta += 1
            print(f"while: {summa:.2f} eurot")

            summa = s
            aasta = 0
            while True:
                if aasta == n:
                    break
                summa = summa * 1.03
                aasta += 1
            print(f"while True: {summa:.2f} eurot")
        except ValueError:
            print("Palun sisestage arv.")

    # Ülesanne 10
    # Klaviatuurilt sisestatakse 10 arvu paari.
    # Võrdle igas paaris olevaid arve ja väljasta neist suurem arv.
    elif valik == "10":
        try:
            esimesed = []  # sisestan paarid ühe korra listi
            teised = []
            for i in range(10):
                print(f"--- {i + 1}. arvupaar ---")
                esimesed.append(float(input("Sisesta esimene arv: ")))
                teised.append(float(input("Sisesta teine arv: ")))

            print("for-tsükkel")
            for i in range(10):
                if esimesed[i] > teised[i]:
                    print(f"Suurem arv on: {esimesed[i]}")
                elif teised[i] > esimesed[i]:
                    print(f"Suurem arv on: {teised[i]}")
                else:
                    print(f"Arvud on võrdsed: {esimesed[i]}")

            print("while-tsükkel")
            i = 0
            while i < 10:
                if esimesed[i] > teised[i]:
                    print(f"Suurem arv on: {esimesed[i]}")
                elif teised[i] > esimesed[i]:
                    print(f"Suurem arv on: {teised[i]}")
                else:
                    print(f"Arvud on võrdsed: {esimesed[i]}")
                i += 1

            print("while True ja break")
            i = 0
            while True:
                if i == 10:
                    break
                if esimesed[i] > teised[i]:
                    print(f"Suurem arv on: {esimesed[i]}")
                elif teised[i] > esimesed[i]:
                    print(f"Suurem arv on: {teised[i]}")
                else:
                    print(f"Arvud on võrdsed: {esimesed[i]}")
                i += 1
        except ValueError:
            print("Palun sisestage arv.")

    # Ülesanne 11
    # Leia kahekohaliste paaritute arvude korrutis, mis on jaguvad juhuslikult genereeritud arvuga.
    elif valik == "11":
        juhuslik_arv = random.randint(1, 10)  # genereerin ühe korra
        print(f"Juhuslikult genereeritud arv on: {juhuslik_arv}")

        korrutis = 1
        leiti_arv = False
        for arv in range(11, 100, 2):  # paaritud kahekohalised
            if arv % juhuslik_arv == 0:
                korrutis *= arv
                leiti_arv = True
        if leiti_arv:
            print(f"for: {korrutis}")
        else:
            print("Sobivaid arve ei leitud")

        korrutis = 1
        arv = 11
        while arv <= 99:
            if arv % juhuslik_arv == 0:
                korrutis *= arv
            arv += 2
        if leiti_arv:
            print(f"while: {korrutis}")

        korrutis = 1
        arv = 11
        while True:
            if arv > 99:
                break
            if arv % juhuslik_arv == 0:
                korrutis *= arv
            arv += 2
        if leiti_arv:
            print(f"while True: {korrutis}")

    # Ülesanne 12
    # Heina niitmise brigaadis on N niidukit.
    # Esimene niiduk töötas m tundi, iga järgmine 10 minutit rohkem kui eelmine.
    # Leia, kui mitu tundi töötas kogu brigaad kokku.
    elif valik == "12":
        try:
            N = int(input("Sisesta niidukite arv N: "))
            m = float(input("Sisesta esimese töötunnid m: "))

            kokku = 0
            for i in range(N):
                kokku += m + i * 10 / 60  # iga järgmine 10 min ehk 10/60 tundi rohkem
            print(f"for: {kokku:.2f} tundi")

            kokku = 0
            i = 0
            while i < N:
                kokku += m + i * 10 / 60
                i += 1
            print(f"while: {kokku:.2f} tundi")

            kokku = 0
            i = 0
            while True:
                if i == N:
                    break
                kokku += m + i * 10 / 60
                i += 1
            print(f"while True: {kokku:.2f} tundi")
        except ValueError:
            print("Palun sisestage arv.")

    else:
        print("Vale valik")

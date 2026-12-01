while True:
    print("\ntee valik: ")
    print("1. Sisestatakse 15 arvu.")
    print("2. Küsi kasutajalt arv A ja leia kõigi naturaalarvude summa vahemikus 1 kuni A.")
    print("3. Sisestatakse 8 arvu.")
    print("4. Väljasta arvude ruudud vahemikus 10 kuni 20.")
    print("5. Arvuta ainult negatiivsete arvude summa.")
    print("6.Klaviatuurilt sisestatakse N arvu. ")
    print("7.Väljastada ekraanile arvud, mis on K-ga jaguvad vahemikust [A, B]. ")
    print("8. Koosta programm, mis prindib tollide ja sentimeetrite teisendustabeli ")
    print("9.Panka pandi S eurot 3% intressiga. ")
    print("10.  Klaviatuurilt sisestatakse 10 arvu paari. ")
    print("0. Välju")

    valik = input("Vali tegevus: ")

    if valik == "0":
        break
    elif valik == "1":
        # 1
        # Sisestatakse 15 arvu.
        # Määrata, mitu neist on täisarvud.
        for i in range(15):
            try:
                arv = float(input(f"{i + 1}. arv: "))
                if arv.is_integer():
                    print(f"{arv} on täisarv.")
                else:
                    print(f"{arv} ei ole täisarv.")
            except ValueError:
                print("Palun sisestage arv.")
        # while kasutades
        i = 0
        while i < 15:
            try:
                arv = float(input(f"{i + 1}. arv: "))
                if arv.is_integer():
                    print(f"{arv} on täisarv.")
                else:
                    print(f"{arv} ei ole täisarv.")
                i += 1
            except ValueError:
                print("Palun sisestage arv.")
        # while True ja break kasutades
        i = 0
        while True:
            try:
                arv = float(input(f"{i + 1}. arv: "))
                if arv.is_integer():
                    print(f"{arv} on täisarv.")
                else:
                    print(f"{arv} ei ole täisarv.")
                i += 1
                if i == 15:
                    break
            except ValueError:
                print("Palun sisestage arv.")
    elif valik == "2":
        # 2
        # Küsi kasutajalt arv A ja leia kõigi
        # naturaalarvude summa vahemikus 1 kuni A.
        try:
            A = int(input("Sisesta arv A: "))
            summa = 0
            for i in range(1, A + 1):
                summa += i
            print(f"Summa vahemikus 1 kuni {A} on {summa}")
        except ValueError:
            print("Palun sisestage täisarv.")
    elif valik == "3":
        # 3
        # Sisestatakse 8 arvu.
        # Leida nende korrutis (ainult positiivsete arvude puhul).
        korrutis = 1
        for i in range(8):
            try:
                arv = float(input(f"{i + 1}. arv: "))
                if arv > 0:
                    korrutis *= arv
            except ValueError:
                print("Palun sisestage arv.")
        print(f"Positiivsete arvude korrutis on {korrutis}.")
    elif valik == "4":
        # 4
        # Väljastada arvude ruudud vahemikus 10 kuni 20.

        # for kasutades
        for i in range(10, 21):
            print(f"{i}^2 = {i**2}")

        # while kasutades
        i = 10
        while i <= 20:
            print(f"{i}^2 = {i**2}")
            i += 1
    elif valik == "5":
        # 5
        # Arvuta ainult negatiivsete arvude summa N sisestatud arvu seast.
        try:
            N = int(input("Sisesta arvude kogus N: "))
            negatiivsed = 0
            positiivsed = 0
            nullid = 0
            for i in range(N):
                try:
                    arv = float(input(f"{i + 1}. arv: "))
                    if arv < 0:
                        negatiivsed += arv
                    elif arv > 0:
                        positiivsed += 1
                    else:
                        nullid += 1
                except ValueError:
                    print("Palun sisestage arv.")
            print(f"Negatiivsete arvude summa: {negatiivsed}")
            print(f"Positiivsete arvude arv: {positiivsed}")
            print(f"Nullide arv: {nullid}")
        except ValueError:
            print("Palun sisestage täisarv.")
   
    # 6️ Klaviatuurilt sisestatakse N arvu.
    # Koosta programm, mis määrab sisestatud arvude seast:
    elif valik == "6":
        try:
            N = int(input("Sisesta arvude kogus (N): "))
            if N <= 0:
                print("Arvude kogus peab olema suurem kui 0!")
            else:
                negatiivsed = 0
                positiivsed = 0
                nullid = 0
                for i in range(N):
                    arv = float(input(f"Sisesta {i + 1}. arv: "))
                    if arv < 0:
                        negatiivsed += 1
                    elif arv > 0:
                        positiivsed += 1
                    else:
                        nullid += 1                
                print("Negatiivseid arve:", negatiivsed)
                print("Positiivseid arve:", positiivsed)
                print("Nulle:", nullid)
        except ValueError:
            print("Viga! Palun sisesta korrektne arv.")
    elif valik == "7":
        #7 Väljastada ekraanile arvud, mis on K-ga jaguvad vahemikust [A, B].
        try:
            A = int(input("Sisesta vahemiku algus A: "))
            B = int(input("Sisesta vahemiku lõpp B: "))
            K = int(input("Sisesta jagaja K: "))
            for arv in range(A, B + 1):
                if arv % K == 0:
                    print(arv)
        except ValueError:
            print("Viga! Palun sisesta korrektne arv.")
    elif valik == "8":
        # 8️ Koosta programm, mis prindib tollide ja sentimeetrite teisendustabeli
        # (1 toll = 2,5 cm) väärtuste jaoks 1 kuni 20 tolli.
        print("Tollid\tSentimeetrid")
        print("-" * 20)
        for toll in range(1, 21):
            cm = toll * 2.5
            print(f"{toll}\t{cm}")
    elif valik == "9":
        # 9️ Panka pandi S eurot 3% intressiga.
        # Määrata, kui suureks summa muutub N aasta järel.
        try:
            S = float(input("Sisesta algsumma S (eurodes): "))
            N = int(input("Sisesta aastate arv N: "))

            lõppsumma = S * (1.03 ** N)

            print(f"Summa {N} aasta pärast: {lõppsumma:.2f} eurot")
        except ValueError:
            print("Viga! Palun sisesta korrektne arv.")
    elif valik == "10":
        # 🔟 Klaviatuurilt sisestatakse 10 arvu paari.
        # Võrdle igas paaris olevaid arve ja väljasta neist suurem arv.
        for i in range(10):
            a = float(input("Sisesta esimene arv: "))
            b = float(input("Sisesta teine arv: "))
            if a > b:
                print("Suurem arv:", a)
            elif b > a:
                print("Suurem arv:", b)
            else:
                print("Arvud on võrdsed:", a)
    else:
        print("Vale valik")

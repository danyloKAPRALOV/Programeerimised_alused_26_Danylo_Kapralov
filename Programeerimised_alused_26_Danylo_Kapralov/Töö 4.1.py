while True:
    print("\ntee valik: ")
    print("1.ülesanne 1")
    print("2.ülesanne 2")
    print("3.ülesanne 3")
    print("4.ülesanne 4")
    print("5.ülesanne 11")
    print("5 Klassitöö_ülesanne 1")
    print("6 Klassitöö_ülesanne 2")
    print("7 Klassitöö_ülesanne 3")
    print("8 Klassitöö_ülesanne 4")
    print("9 Klassitöö_ülesanne 5")
    print("0. Välju")
    valik = input("Vali tegevus: ")
    if valik == "0":
        break
    elif valik=="5":
        # 1. Ostunimekiri
        # Loo list ['piim', 'leib', 'või'].
        # Lisa lõppu juust, algusesse munad, eemalda või.
        # Sorteeri tähestiku järgi ja väljasta iga toode eraldi real numbriga.


        tooted = ["piim", 'leib', 'või']
        print("Algne nimekiri:\n", tooted)
        tooted.append("juust")
        print("Nimekiri pärast juustu lisamist:\n", tooted)
        tooted.insert(0, "munad")
        print("Nimekiri pärast munade lisamist:\n", tooted)
        tooted.remove('või')
        print("Nimekiri pärast või eemaldamist:\n", tooted)
        tooted.sort()
        print("Nimekiri pärast sorteerimist:\n", tooted)

        for i, toode in enumerate(tooted, 1):
            print(f"{i}. {toode}")
    elif valik=="6":
        # 2. Hinded
        # Antud on hinnete list.
        # Väljasta hinnete arv, keskmine (kaks komakohta),
        # parim ja halvim hinne ning mitu viit on.
        hinnad = [3, 5, 4, 2, 5, 1, 3, 4, 5]
        print("Hunnad on:", hinnad)
        print("Hinnete arv:", len(hinnad))
        keskmine = sum(hinnad) / len(hinnad)
        print("Keskmine hinne: {:.2f}".format(keskmine))
        print("Parim hinne:", max(hinnad))
        print("Halvim hinne:", min(hinnad))
        print("Viite on:", hinnad.count(5))
    elif valik=="7":
        # 3. Nädalapäev
        # Salvesta nädalapäevade nimed listi.
        # Küsi number 1–7 ja väljasta vastav päev ilma if…elif-ahelata, kasutades indeksit.
        # Kontrolli, et number oleks õiges vahemikus.
        nadalapaevad = ["esmaspäev",
                        "teisipäev"
                        "kolmapäev"
                        "nelipäev"
                        "reede"
                        "laupäev"
                        "pühapäev"]
        while True:
            try:
                number = int(input("Sisesta number 1-7:"))
                if 1 <= number <= 7:
                    break
                else:
                    print("Palun sisesta number vahemikus 1-7.")
            except ValueError:
                print("See ei ole täisarv")
        print(f"{number}. päev on {nadalapaevad[number - 1]}")
    elif valik=="8":
        # 4. Viis arvu
        # Küsi kasutajalt 5 arvu ja salvesta need listi.
        # Väljasta list sisestamise järjekorras, tagurpidi ja kasvavalt sorteerituna.
        arvud = []
        for i in range(5):
            while True:
                try:
                  arv = float(input("Sisesta arv: "))
                  arvud.append(arv)
                except ValueError:
                    print("See ei ole arv.")
        print("Sisestatud arvud:", arvud)
        print("Arvud tagurpidi:", arvud[::-1])
        print("Arvud kasvavalt sorteerituna:", sorted(arvud))
        print("Arvud kahanevalt sorteerituna:", sorted(arvud, reverse=True))
    elif valik=="9":
        #5 
        from random import *
        arvud = []
        for i in range(10):
            arvud.append(randint(1, 100))
        print("Juhuslikud arvud:", arvud)
        paarisarvud = []
        paaritud_arvud = []
        for arv in arvud:
            if arv % 2 == 0:
                paarisarvud.append(arv)
            else:
                paaritud_arvud.append(arv)
    elif valik=="1":
        # 1. Kordustega nimed 🔁
        # Antud on loend, kus nimed korduvad. Koosta programm, mis väljastab nimed ilma kordusteta.
        nimed = ["Mati" , "Mari", "Mati", "Mari","Mati", "Petro"]
        unikalsed_nimed=[]#Mati koos indexiga 0 ja lisame Mari koos indexiga 1 ja lisame Petro koos indexiga 2
        for nimi in nimed:
            if nimi not in unikalsed_nimed:
                unikalsed_nimed.append(nimi)
        for nimi in unikalsed_nimed:
            print(nimi)
    elif valik=="2":
        # 2. Vanused 🎂
        # Koosta vanuste loend ja leia:
        # suurim vanus,
        # väikseim vanus,
        # kogusumma,
        # keskmine.

        vanused =[16,67,34,26,21,89,41]
        suurim_vanus=max(vanused)
        vähim_vanus=min(vanused)
        kogusumma=sum(vanused)
        keskmine = kogusumma/len(vanused)
        print("Vanuste loend", vanused)
        print("Suurim vanus", suurim_vanus)
        print("Väikseim vanus", vähim_vanus)
        print("Keskmise vanus",round(keskmine,2))
    elif valik=="3":
        # 3. Tärnide lintdiagramm ⭐
        # Kasuta loendis olevaid arve ja joonista tärnidest diagramm. Näiteks loendi [18, 19, 32, 41, 52, 12] korral:
        arvud =  [18, 19, 32, 41, 52, 12]
        for arv in arvud:
            print("*" * arv)
    elif valik=="4":
        # 4. „Arvud“ 🤷‍
        # Leia loendi suurim arv, jaga see loendi pikkusega ja pane tulemus suurima arvu asemele.
        arvud=[43,56,78,23,12,66]
        suurim = max(arvud)
        tulemus = suurim/len(arvud)  # täisarvulise jagamise jaoks kasuta "/"
        indeks = arvud.index(suurim)
        arvud[indeks] = tulemus
        print(arvud)  
    elif valik=="11":
        #11Sorteeri arvude loend absoluutväärtuse järgi:
        # kasvavalt ⬆️
        # või kahanevalt ⬇️
        arvud=[23,2,4,76]
        valik = input("Kas sorteerida kasvavalt (1) või kahanevalt (2)? ") #On vaja küsida kasutaja
        if valik == "1":
            tulemus = sorted(arvud, key=abs)
            print("Kasvavalt absoluutväärtuse järgi:", tulemus)
        elif valik == "2":
            tulemus = sorted(arvud, key=abs)
            print("Kahanevalt absoluutväärtuse järgi:", tulemus)
        else:
            print("Tundmatu valik!")
    else:
        print("Vale valik")

            
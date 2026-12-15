from Minu_Oma_Moodul import * 

#Funktsioon tervita()
kasutaja=input("Sisesta oma nimi: ")
tervita(kasutaja)
tervita("Kati")

# Funktsioon korruta()
print(korruta(5 , 10))

korrutis=korruta(3,4)
print(korrutis)
arv1=float(input("Sisesta esimene arv: "))
arv2=float(input("Sisesta teine arv:"))
print(korruta(arv1,arv2))

#Funktsioon nelinurk()
l = float(input("Laius:"))
k = float(input("kõrgus:"))
S,P = nelinurk(l,k)
print(f"Nelinurga pindala on:{S}")
print(f"Nelinuurga perimeeter on: {P}")

#Funktsioon tervita_keelega()
nimi=input("Sisesta oma nimi.")
tervita_keelega(nimi)

keel=input("Sisesta oma eelistud keel (et/en/ru): ")
tervita_keelega(nimi, keel)

#Funktsioon arvuta_käibemaks
while True:
    try:
        hind = float(input("Sisesta toote hind ilma käibemaksuta: "))
        if hind < 0:
            print("Hind ei saa olla negatiivne. Proovi uuesti.")
            continue
        break
    except ValueError:
        print("Palun sisesta kehtiv arv.")

käibemaks = arvuta_käibemaks(hind)
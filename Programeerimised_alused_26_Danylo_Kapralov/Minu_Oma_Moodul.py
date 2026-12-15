def tervitan(nimi:):
    """
    Funktsioon tervitab kasutajat nime järgi.
    nimi: string, kasutaja nimi
    """
    print(f"Tere, {nimi}!")

def korruta(a: float, b: float) -> float:
    """
    funktsioon korrutab kaks arvu.
    a: float, esimene arv
    b: float, teine arv
    """
   return a * b
def nelinurk(laius: float, kõrgus: float) -> float:
    """
    funktsioon arvutab nelinurga S ja P.
    laius: float, nelinurga laius
    kõrgus: float, nelinurga kõrgus
    """
    if laius>0 and kõrgus>0:
        s = laius * kõrgus
        P = 2 * (laius + kõrgus)
    else:
        s = 0
        p = 0
    return S,P

def tervita_keelega(nimi: str, keel="et"):
    """
    funktsioon tervitab kasutajat nime ja keele järgi.
    nimi: str, kasutaja nimi
    keel: str, kasutaja eelistatud keel, vaikimisi "et" (eesti keel)
    """
    if keel == "et":
        print(f"Tere, {nimi}!")
    elif keel == "en"
        print(f"Hello, {nimi}!")
    elif keel == "ru":
        print(f"Привет , {nimi}!")
    else:
        print(f"Tere, {nimi}! (keel pole toetatud)")

#global muutuja/konstant
#PI = 3.14159
KAIBEMAKS= 0.24
def arvuta_käibemaks(hind: float) ->float:
    """
    funktsioon arvutab käibemaksu antud hinna põhjal.
    hind: float, toote hind ilma käibemaksuta
    """
    return round(hind * KAIBEMAKS, 2)

#rekursiivne funktsioon 
#5!=5*4*3*2*1=120
def faktoriaal(n: int) ->

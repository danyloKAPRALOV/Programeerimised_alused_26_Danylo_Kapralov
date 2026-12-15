#2
import math
def square(kulg: float) -> float:
    """
    funktsioon arvutab ruudu P, S ja diagonaali.
    kulg: float, ruudu külje pikkus
    """
    umbermoot = 4 * kulg 
    pindala = kulg ** 2 #ruudus
    diagonaal = round(kulg * math.sqrt(2), 2)
    return umbermoot, pindala, diagonaal

print(square(4))


#3
def season(kuu: int) -> str:
    """
    funktsioon tagastab kuu numbri põhjal aastaaja.
    kuu: int, kuu number (1 kuni 12)
    """
    if kuu == 12 or kuu == 1 or kuu == 2: # "1" ja "2" see on kuud
        return "talv"
    elif 3 <= kuu <= 5:
        return "kevad"
    elif 6 <= kuu <= 8:
        return "suvi"
    elif 9 <= kuu <= 11:
        return "sügis"
    else:
        return "Vigane kuu number"

print(season(4))
#7
import math

def circle(raadius: float) -> float:
    """
    funktsioon arvutab ringi ümbermõõdu ja pindala.
    raadius: float, ringi raadius
    """
    umbermoot = round(2 * math.pi * raadius, 2)
    pindala = round(math.pi * raadius ** 2, 2)
    return umbermoot, pindala

print(circle(3))

#9
def greet(nimi: str, keel: str = "et") -> str:
    """
    funktsioon tagastab tervituse vastavalt keelele.
    nimi: str, inimese nimi
    keel: str, keele kood ("et" või "en"), vaikimisi "et"
    """
    if keel == "en":
        return f"Hello, {nimi}!"
    return f"Tere, {nimi}!"

print(greet("Mari"))
print(greet("Mari", "en"))
#11
def bank(a: float, years: int) -> float:
    """
    funktsioon arvutab pangahoiuse lõppsumma 10% aastaintressiga.
    a: float, algsumma eurodes
    years: int, aastate arv
    """
    for _ in range(years): #kuvab kui palju aastat korduvad
        a = a * 1.1
    return round(a, 2) #ümardab 

print(bank(1000, 3))


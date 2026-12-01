print("*** Arvu numbrid ***")
print()

while True:
       try:
            arv = abs(int(input("Sisesta täisarv => "))) #sisesta 1 sulg
            break
       except ValueError: # Sisesta ":"
            print("See ei ole täisarv")
if arv == 0: # sisesta " = "
    print("Nulliga pole mõtet midagi teha")
else:
    kogus = 0
    summma = 0 
    suurim = 0  # Muutuja suurima numbri hoidmiseks
    b = arv
    while b > 0:
        number = b % 10
        summma += number # peab olema += mitte =+
        kogus += 1
        
        if number > suurim: # Kontrollime, kas praegune number on seni leitutest suurem
            suurim = number
        b = b // 10 
    print("Arvus on", kogus, "numbrit")
    print("Numbrite summa:", summma) 
    print("Suurim number:", suurim)




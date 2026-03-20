kontakter = []

def lagg_till_kontakt():
    namn = input("Namn: ")
    nummer = input("Nummer: ")
    
    kontakt = {"namn": namn, "nummer": nummer}
    kontakter.append(kontakt)
    
    print("Kontakt sparad!\n")

def visa_kontakter():
    if not kontakter:
        print("Inga kontakter.\n")
        return
    
    for k in kontakter:
        print(f"{k['namn']} - {k['nummer']}")
    print()

def sok_kontakt():
    sok = input("Sök namn: ").lower()
    
    hittad = False
    for k in kontakter:
        if sok in k["namn"].lower():
            print(f"{k['namn']} - {k['nummer']}")
            hittad = True
    
    if not hittad:
        print("Ingen kontakt hittades.")
    print()

def sortera_kontakter():
    kontakter.sort(key=lambda x: x["namn"])
    print("Kontakter sorterade!\n")
    
# telefon menyn
def meny():
    while True:
        print("1. Lägg till kontakt")
        print("2. Visa kontakter")
        print("3. Sök kontakt")
        print("4. Sortera kontakter")
        print("5. Avsluta")
        
        val = input("Välj: ")
        
        if val == "1":
            lagg_till_kontakt()
        elif val == "2":
            visa_kontakter()
        elif val == "3":
            sok_kontakt()
        elif val == "4":
            sortera_kontakter()
        elif val == "5":
            break
        else:
            print("Fel val\n")

meny()
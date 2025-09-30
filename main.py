import random

def tulajdonsaglap(nev, fegyver, hp, harc_szam):
    print("=" * 50)
    print("  HARCOS TULAJDONSÁGLAP  ")
    print("=" * 50)
    print(f"  Harcos neve: {nev}")
    print(f"  Választott fegyver: {fegyver}")
    print(f"  Életerő: {hp}")
    print(f"  Harc száma: {harc_szam}")
    print("=" * 50)
    print()

print(" Szörnyek és fegyverek játék ")
print()

nev = input("Add meg a neved harcos: ")
print(f"Üdvözöllek {nev} a játékban!")
print("Ebben a játékban szörnyekkel kell harcolnod különböző fegyverekkel.")
print()
print(" Tippek a harcokhoz:")
print("1. A kard erősebb a troll ellen.")
print("2. A varázspálca hatékony a boszorkányok ellen.")
print("3. Az íj jó választás a sárkányok ellen.")
print()

hp = 5
szornyek = ["sarkany", "troll", "boszorkany"]

for harc in range(1, 4):
    print(f" {harc}. HARC ")
    szorny = random.choice(szornyek)
    print(f"Egy óriási {szorny} jelent meg előtted!")
    
    fegyver = input("Válaszd ki a fegyvert (varázspálca, íj, kard): ")
    
    if szorny == "troll" and fegyver == "kard":
        print("\n" + "*" * 40)
        print("   GYŐZELEM! ")
        print("  Életerőd növekszik!")
        print("*" * 40 + "\n")
        hp = hp + 1
    elif szorny == "boszorkany" and fegyver == "varázspálca":
        print("\n" + "*" * 40)
        print("    GYŐZELEM! ")
        print("  Életerőd növekszik!")
        print("*" * 40 + "\n")
        hp = hp + 1
    elif szorny == "sarkany" and fegyver == "íj":
        print("\n" + "*" * 40)
        print("    GYŐZELEM! ")
        print("  Életerőd növekszik!")
        print("*" * 40 + "\n")
        hp = hp + 1
    else:
        print("\n" + "X" * 40)
        print("   VERESÉG! ")
        print("  Életerőd csökken!")
        print("X" * 40 + "\n")
        hp = hp - 2
    
    tulajdonsaglap(nev, fegyver, hp, harc)
    
    if hp <= 0:
        print(" MEGHALTÁL! JÁTÉK VÉGE ")
        break
    
    if harc < 3:
        print("Folytatódik a harc...\n")

if hp > 0:
    print(" Gratulálok! Túlélted mind a három harcot! ")
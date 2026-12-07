print ("Welkom bij Lana's resturant !!")

menu ={
    "Pizza": 12.50,
    "Soep": 6.00,
    "Pasta": 11.00,
    "salade":8.50,
    "ijs": 4.50
}


def toon_menu():
    print("-------MENU-------")
    for gerecht, prijs in menu.items():
        print(gerecht, prijs)

def doe_bestelling():
    gerecht = input("Wat wilt u bestellen?")

    if gerecht in menu :
        print (f"U heeft {gerecht} besteld. Prijs: €{menu[gerecht]:.2f}")

    else :
        print("Dit gerecht staat niet op het menu.")

while True:
    print ("1 - toon het menu")
    print ("2 - Doe een besteling ")
    print ("3 - Rond de besteling af")

    keuze = input ("Maak een Keuze :")
    if keuze == "1":
        toon_menu ()
    elif keuze =="2":
        toom_besteling()
    elif keuze =="3":
        print ("Bedankt voor uw besteling!")
        break 
    else :
        print ("ongeldig invoer!")
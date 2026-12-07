print ("Welkom bij LanaGrand resturant !!")

menu ={
    "Pizza": 12.50,
    "Soep": 6.00,
    "Pasta": 11.00,
    "Salade":8.50,
    "Ijs": 4.50
}
for gerecht, prijs in menu.items():
    print (gerecht , prijs)

while True:
    print ("1 - toon het menu")
    print ("2 - Doe een besteling ")
    print ("3 - Rond de besteling af")

    keuze = input ("Maak een Keuze :")
    if keuze == "1":
        toon_menu ()
    if keuze =="2":
        toom_besteling()
    if keuze =="3":
        print ("Bedankt voor uw besteling!")
        break 
    else :
        print ("ongeldig invoer!")
Sözlük = {"arm": "motorlar çalıştırılır", 
          "disarm": "motorlar durdurulur",
          "land": "iniş için hazırlanılır",
          "takeoff": "irtifa belirlenir",
          "move": "koordinatlar belirlenir"}

istek = input("Anlamına bakmak istediğiniz komutu yazınız:  ").lower().strip()

if istek in Sözlük:
    print("{} sözcüğünün anlamı : {}".format(istek, Sözlük[istek]))

else:
    print("Aradığınız kelime sözlükte yok!")


if istek not in Sözlük:
    aranan = input("Aradığınız kelimeyi sözlüğe eklemek istiyorsanız aradığınız kelimeyi yazın").lower().strip()
    anlam = input ("Aradığınız kelimenin anlamını giriniz").lower().strip()

    Sözlük.update({aranan: anlam})

    print(Sözlük)

        
    


  
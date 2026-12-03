import math
class Karakter:
    def __init__(self, isim, x, y):
        self.isim = isim
        self.x = x
        self.y = y
        self.hedef_x = 10
        self.hedef_y = 10

    def hareket_et(self, yön, adım_sayısı):
        if yön == "yukarı":
            self.y += adım_sayısı
        elif yön == "aşağı":
            self.y -= adım_sayısı
        elif yön == "sağa":
            self.x += adım_sayısı
        elif yön == "sola":
            self.x -= adım_sayısı
        else:
            print("Geçersiz yön. Lütfen 'yukarı', 'aşağı', 'sağa' veya 'sola' girin.")

        print(f"{self.isim} yeni konumu: ({self.x}, {self.y})")
    def konum_göster(self):
        print(f"{self.isim} konumu: ({self.x}, {self.y})")

    def mesafe_hesapla(self):
        mesafe = math.sqrt((self.hedef_x - self.x) ** 2 + (self.hedef_y - self.y) ** 2)
        return mesafe 


    
karakter = Karakter (input("Karakterin ismini girin: "), int(input("Karakterin x koordinatını girin: ")), int(input("Karakterin y koordinatını girin: ")))


bulunan_mesafe = karakter.mesafe_hesapla()
print(f"{karakter.isim} hedefe olan mesafe: {bulunan_mesafe}")

karakter.hareket_et ("sağa", 5)

yeni_mesafe = karakter.mesafe_hesapla()
print(f"{karakter.isim} hedefe olan yeni mesafe: {yeni_mesafe}")

      
if yeni_mesafe < 2:
    print(f"{karakter.isim} hedefe yaklaştı.")
else:
    print(f"{karakter.isim} hedefe yaklaşamadı.")

if yeni_mesafe == 0:
    print(f"{karakter.isim} hedefe ulaştı.")
    

karakter.konum_göster()








class Karakter:
    def __init__(self, isim, x, y):
        self.isim = isim
        self.x = x
        self.y = y

    def konum_göster(self):
        print(f"{self.isim} konumu: ({self.x}, {self.y})")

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


isim = input("Karakterin ismini girin: ")
x = int(input("Karakterin x koordinatını girin: "))
y = int(input("Karakterin y koordinatını girin: "))

karakter = Karakter(isim, x, y)
karakter.konum_göster()

yön = input("Karakterin hareket ettirileceği yönü girin: ")
adım_sayısı = int(input("Karakterin adım sayısı girin: "))

karakter.hareket_et(yön, adım_sayısı)
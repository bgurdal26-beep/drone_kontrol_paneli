class Harf_sayacı:
    def __init__(self):
        self.sesli_harfler = ("aeıioöuü")
        self.sessiz_harfler = ("bcçdfghjklmnprsştvyz")
        self.sayaç_sesli = 0
        self.sayaç_sessiz = 0

    def kelime_sor(self):
        return input("Bir kelime girin:  ")
    def seslidir(self , harf):
        return harf in self.sesli_harfler()
    def sessizdir(self , harf):
        return harf in self.sessiz_harfler()

    def arttır(self):
        for harf in self.kelime:
            if self.sesli_harfler(harf):
                self.sayaç_sesli += 1

            if self.sessiz_harfler(harf):
                self.sayaç_sessiz += 1

            return (self.sayaç_sesli, self.sayaç_sessiz)

    def ekrana_bas(self):
        mesaj= ("{} kelimesinde {} sesli {} sessiz harf var.")
        mesaj.format(self.kelime , self.sayaç_sesli, self.sayaç_sessiz)

    def çalıştır(self):
        self.kelime = self.kelime_sor()
        self.ekrana_bas()


if __name__ == "__main__":
    sayaç = Harf_sayacı()
    sayaç.çalıştır()

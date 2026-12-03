
class ogrenci:
    def __init__(self, ad, soyad, numara):
        self.ad = ad
        self.soyad = soyad
        self.numara = numara

    def bilgileri_goster(self):
        print(f"Ad: {self.ad}, Soyad: {self.soyad}, Numara: {self.numara}")

öğrenci1 = ogrenci("Ali", "Yılmaz", 12345)
öğrenci1.bilgileri_goster()


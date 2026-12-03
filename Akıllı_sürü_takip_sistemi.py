class İHA:
    def __init__(self, id, x, y, batarya=100):
        self.id_num = id
        self.x = x
        self.y = y
        self.batarya = batarya

    def hareket_et (self):
        if self.batarya > 0:
            yön = input(f"{self.id_num} numaralı İHA'nın hareket ettirileceği yönü girin (yukarı, aşağı, sağa, sola): ")
            adım_sayısı = int(input(f"{self.id_num} numaralı İHA'nın adım sayısını girin: "))

    
            
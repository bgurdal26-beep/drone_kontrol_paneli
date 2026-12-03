import sys #İşletim sistemini çağırır.
from PyQt6.QtWidgets import QApplication, QMainWindow, QPushButton, QVBoxLayout #PyQt6 kütüphanesinden QtWidgets ana modülünden QApplication, QMainWindow, QPushButton ve QVBoxLayout sınıflarını çağırır.


class DroneArayuz (QMainWindow): # kalıp nesne oluşturuyoruz.
    def __init__(self):
        super().__init__() # Özelliklerini QMainWindow dan miras alan bir pencere oluşturuyoruz.
        self.setWindowTitle("Benim İlk Drone Arayüzüm") # pencerenin başlığını belirliyoruz.
        self.setGeometry(100, 100, 800, 600) # pencerenin boyutlarını ve konumunu belirliyoruz.
        self.buton_oluştur() # buton oluşturma fonksiyonunu çağırıyoruz.
    def drone_başlat (self): # drone_başlat adında bir komut oluşturuyoruz.
        print("Drone başlatıldı!") 
        self.kutu = QVBoxLayout() # QVBoxLayout sınıfından bir nesne oluşturuyoruz ve QVBoxLayout değişkenine atıyoruz.
        self.button = QPushButton("Drone'u Başlat") # tıklanabilir bir buton oluşturuyoruz ve butonun üzerine yazılacak metni belirliyoruz.
        self.kutu.addWidget (self.button) 
    def buton_oluştur (self):
        self.button = QPushButton("Drone'u Başlat", self) # tıklanabilir bir buton oluşturuyoruz ve butonun üzerine yazılacak metni belirliyoruz.
        self.button.setGeometry(350, 250, 100, 50) # butonun boyutlarını ve konumunu belirliyoruz.
        self.button.clicked.connect(self.drone_başlat) # butona tıklandığında drone_başlat fonksiyonunun çalışmasını sağlıyoruz.     
        ana_gövde = QWidget() 

if __name__ == "__main__": # Güvenlik kilididir, karmaşık ve uzun programlarda arka tarafta pencerenin açılmasını önler. Bu sayede programın sadece bu dosya çalıştırıldığında açılmasını sağlar.

 app = QApplication(sys.argv) # QApplication ile işletim sisteminden argümanları alıyoruz ve uygulamayı başlatıyoruz. (sys.argv ile dışarıdan girilen inputlar alınır.)

 pencere = DroneArayuz() #DroneArayuz kalıbından bir nesne oluşturuyoruz ve pencere değişkenine atıyoruz.

 pencere.show() # soyut olarak oluşturulan pencere nesnesini ekranda görünür hale getiriyoruz.


 sys.exit(app.exec()) # bu komut sayesinde uygulama kullanıcı tarafından kapatılana kadar pencere açık kalır.


  



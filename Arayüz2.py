import paho.mqtt.client as mqtt
import json
import sys 
from PyQt6.QtWidgets import QApplication, QMainWindow, QPushButton, QVBoxLayout, QHBoxLayout, QWidget, QLineEdit, QLabel

class Kontrol_paneli(QMainWindow):
    def __init__(self):
        super().__init__()  
        self.arm_button = QPushButton("Arm")
        self.arm_button.clicked.connect(self.tiklandi)
        self.disarm_button = QPushButton("Disarm")
        self.disarm_button.clicked.connect(self.tiklandi)
        self.land_button = QPushButton("Land")
        self.land_button.clicked.connect(self.tiklandi)
        self.takeoff_button =  QPushButton("Takeoff")
        self.takeoff_button.clicked.connect(self.tiklandi)
        self.move_button = QPushButton("Move")
        self.move_button.clicked.connect(self.tiklandi)
        self.takeoff_input = QLineEdit()
        self.move_x_input = QLineEdit()
        self.move_y_input = QLineEdit()
        self.move_x_etiketi = QLabel("X: ")
        self.move_y_etiketi = QLabel("Y: ")
        self.setWindowTitle("Drone Kontrol Paneli")
        self.resize(400, 300)
        self.istemcim = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2) # 2. sürüm kurallarını kullan diyen standart bir kod.
        self.istemcim.loop_start()
        self.istemcim.connect("test.mosquitto.org" , 1883, 60)
        # test.mosquitto.com

    
        x_nesnesi = QHBoxLayout() # Horizontal = Yatay
        x_nesnesi.addWidget(self.move_x_etiketi)
        x_nesnesi.addWidget(self.move_x_input)

    
        y_nesnesi = QHBoxLayout()
        y_nesnesi.addWidget(self.move_y_etiketi)
        y_nesnesi.addWidget(self.move_y_input)

        takeoff_nesnesi = QHBoxLayout()
        takeoff_nesnesi.addWidget(self.takeoff_button)
        takeoff_nesnesi.addWidget(self.takeoff_input)
                        

        sol_sütun = QVBoxLayout() # Vertical = Dikey
        sol_sütun.addWidget(self.arm_button)
        sol_sütun.addWidget(self.disarm_button)
        sol_sütun.addWidget(self.land_button)


        sağ_sütun = QVBoxLayout()
        sağ_sütun.addLayout(takeoff_nesnesi)
        sağ_sütun.addLayout(x_nesnesi)
        sağ_sütun.addLayout(y_nesnesi)
        sağ_sütun.addWidget(self.move_button)
        

 
        ana_layout = QHBoxLayout()
        ana_layout.addLayout(sol_sütun)
        ana_layout.addLayout(sağ_sütun)
        

        merkez_widget = QWidget()
        merkez_widget.setLayout(ana_layout)
        self.setCentralWidget(merkez_widget)

    
    def tiklandi(self): # Türkçe karakter kullanınca zsh hatası aldım. (tıklandı)
       basılan_buton = self.sender()
       if basılan_buton is None:
           return 
       buton_metni = basılan_buton.text()
       print("Basılan buton: {}".format(buton_metni))
       komut_verisi = None # ilk başta komut_verisi nin boş olduğunu söyledik.
       

       if buton_metni =="Arm":
           komut_verisi = {"komut": "arm"}
           print("Motorlar aktif hale getiriliyor.")
       elif buton_metni == "Disarm":
           komut_verisi = {"komut": "disarm"}
           print("Çalışan motorlar durduruluyor.")
           
       elif buton_metni == "Land":
           komut_verisi = {"komut": "land"}
           print("İniş için hazırlanılıyor.")
           

       elif buton_metni == "Takeoff":
           
           irtifa_metni = self.takeoff_input.text().strip()
           if not irtifa_metni:
               print("Bu kısım boş bırakılamaz, sayısal bir değer girinz!")
               return
           
           try:
              irtifa_değeri = float(irtifa_metni)
              print("İrtifa hazırlandı == İrtifa: {}". format(irtifa_değeri))
              komut_verisi = {"komut": "takeoff" , "irtifa": irtifa_değeri}
           except ValueError:
              print("Hata: İrtifa değeri sayısal olmalıdır.")
              return
              
       

       elif buton_metni == "Move":
           x_metni = self.move_x_input.text().strip() # strip = boşlukları temizleme
           y_metni = self.move_y_input.text().strip()

           if   not x_metni or not y_metni:
             print("x ve y değerlerinin girilmesi zorunludur.")
             return
       
           
           try:
            x_değeri = float(x_metni)
            y_değeri = float(y_metni)
            print("Hareket konumu hazırlandı == X değeri: {}    Y değeri: {}".format(x_değeri, y_değeri))
            komut_verisi = {"komut": "move" , "x": x_değeri , "y": y_değeri}
            
           except ValueError:
            print("Hata: x ve y değerleri sayısal olmalıdır.")
            return

       if komut_verisi is None:
          return
         

       taşınan_mesaj = json.dumps(komut_verisi) # dump string == json formatında broker ın anlayacağı metne çevirme
       self.istemcim.publish("drone/komut" , taşınan_mesaj)
           


    

app = QApplication(sys.argv) 
pencere = Kontrol_paneli()
pencere.show()
sys.exit(app.exec())
 
 
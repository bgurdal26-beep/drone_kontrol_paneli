import json
import time
from pymavlink import mavutil
import paho.mqtt.client as mqtt

# 1. ArduPilot SITL bağlantısı (Simülasyon bağlantısı)
print("ArduPilot SITL simülasyonuna bağlanılıyor...")
master = mavutil.mavlink_connection("tcp:127.0.0.1:5760")
master.wait_heartbeat()
print("SITL Bağlantısı Başarılı! Drone aktif.")


# 2. MQTT Mesaj Geldiğinde Çalışacak Fonksiyon
def on_message(client, userdata, msg):
  try:
    mesaj_govdesi = msg.payload.decode("utf-8")
    veri = json.loads(mesaj_govdesi)
    print(f"MQTT'den komut geldi: {veri}")

    komut = veri.get("komut")

    if komut == "arm":
      # MAVLink arm komutu
      master.arducopter_arm()
      print("-> Drone ARM edildi (Motorlar açıldı).")

    elif komut == "takeoff":
      irtifa = veri.get("irtifa", 10)
      master.mav.command_long_send(
          master.target_system,
          master.target_component,
          mavutil.mavlink.MAV_CMD_NAV_TAKEOFF,
          0,
          0,
          0,
          0,
          0,
          0,
          0,
          irtifa,
      )
      print(f"-> Drone {irtifa} metreye kalkış yapıyor.")

    elif komut == "land":
      master.set_mode("LAND")
      print("-> Drone inişe geçiyor.")

  except Exception as e:
    print(f"Mesaj işlenirken hata oluştu: {e}")


# 3. MQTT Client Ayarları
client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.on_message = on_message

print("MQTT Broker'a bağlanılıyor...")
client.connect("test.mosquitto.org", 1883, 60)
client.subscribe("drone/komut")

# Sürekli dinlemede kalması için loop başlatıyoruz
client.loop_start()
print("Köprü aktif! Arayüzden komut bekleniyor...")

try:
  while True:
    time.sleep(1)
except KeyboardInterrupt:
  print("Köprü kapatılıyor...")
  client.loop_stop()

  
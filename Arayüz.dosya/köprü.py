import json
from pymavlink import mavutil
import paho.mqtt.client as mqtt

# 1. ArduPilot SITL simülasyonuna bağlanma
# (Bilgisayarında çalışan SITL'in varsayılan TCP portu: 5763)
print("ArduPilot SITL simülasyonuna bağlanılıyor...")
master = mavutil.mavlink_connection("tcp:127.0.0.1:5763")

# SITL'den ilk "kalp atışı" (heartbeat) sinyali gelene kadar bekle
master.wait_heartbeat()
print(
    f"ArduPilot SITL bağlantısı başarılı! Sistem ID: {master.target_system},"
    f" Komponent ID: {master.target_component}"
)


# 2. MQTT'den mesaj geldiğinde otomatik tetiklenecek fonksiyon
def on_message(client, userdata, message):
  try:
    # Gelen MQTT mesajını çöz (JSON formatında olduğunu varsayıyoruz)
    payload_str = message.payload.decode("utf-8")
    veri = json.loads(payload_str)
    komut = veri.get("komut")

    print(f"\n[MQTT] Yeni komut alındı -> {komut} | Veri: {veri}")

    # --- ARM KOMUTU ---
    if komut == "arm":
      master.mav.command_long_send(
          master.target_system,
          master.target_component,
          mavutil.mavlink.MAV_CMD_COMPONENT_ARM_DISARM,
          0,
          1,  # 1: Arm et (motorları çalıştır)
          0,
          0,
          0,
          0,
          0,
          0,
      )
      print("-> [MAVLink] Drone ARM edildi (Motorlar aktif).")

    # --- DISARM KOMUTU ---
    elif komut == "disarm":
      master.mav.command_long_send(
          master.target_system,
          master.target_component,
          mavutil.mavlink.MAV_CMD_COMPONENT_ARM_DISARM,
          0,
          0,  # 0: Disarm et (durdur)
          0,
          0,
          0,
          0,
          0,
          0,
      )
      print("-> [MAVLink] Drone DISARM edildi.")

    # --- LAND (İNİŞ) KOMUTU ---
    elif komut == "land":
      master.mav.command_long_send(
          master.target_system,
          master.target_component,
          mavutil.mavlink.MAV_CMD_NAV_LAND,
          0,
          0,
          0,
          0,
          0,
          0,
          0,
          0,
      )
      print("-> [MAVLink] Drone iniş (Land) moduna geçirildi.")

    # --- TAKEOFF (KALKIŞ) KOMUTU ---
    elif komut == "takeoff":
      irtifa = float(veri.get("irtifa", 5.0))  # Varsayılan 5 metre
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
          irtifa,  # Hedef irtifa (metre)
      )
      print(f"-> [MAVLink] Drone {irtifa} metreye kalkış yapıyor.")

    # --- MOVE (HAREKET / YÖNELME) ÖRNEĞİ ---
    elif komut == "move":
      x = veri.get("x")
      y = veri.get("y")
      print(
          f"-> [MAVLink] Konut hedefi işlendi: X={x}, Y={y} (Gerekirse konum"
          " komutları eklenebilir)"
      )

  except Exception as e:
    print(f"Hata oluştu: {e}")


# 3. MQTT Client (İstemci) Ayarları ve Bağlantısı
# (Kodunda kullandığın CallbackAPIVersion.VERSION2 sürüm yapısına uygun)
istemci = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
istemci.on_message = on_message

# Not: Kendi yerel broker'ını veya arayüzde kullandığın adresi buraya yazmalısın.
# Eğer bilgisayarında Mosquitto broker çalışıyorsa "127.0.0.1" yazabilirsin.
broker_adresi = "test.mosquitto.org"
print(f"MQTT Broker ({broker_adresi}) bağlantısı kuruluyor...")

istemci.connect(broker_adresi, 1883, 60)
print("Köprü dosyası çalışıyor ve MQTT broker'a bağlanılıyor...")
istemci.subscribe("drone/komut")

print("Köprü kod aktif! MQTT mesajları bekleniyor...\n")

# Sürekli dinlemede kalmasını sağlar
istemci.loop_forever()
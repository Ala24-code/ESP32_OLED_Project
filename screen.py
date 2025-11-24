import network
import ntptime
from machine import Pin, I2C
from time import localtime, sleep
from ssd1306 import SSD1306_I2C

# --- CONFIG WIFI ---
WIFI_SSID = "iPhone T.Ala"
WIFI_PASS = "Ala242004."

# --- CONNEXION WIFI ---
wifi = network.WLAN(network.STA_IF)
wifi.active(True)
wifi.connect(WIFI_SSID, WIFI_PASS)

print("Connexion au WiFi...")
while not wifi.isconnected():
    sleep(0.5)
print("WiFi OK :", wifi.ifconfig())

# --- SYNCHRO NTP ---
try:
    ntptime.settime()
    print("Heure synchronisee !")
except:
    print("Erreur NTP")

# --- INIT OLED ---
i2c = I2C(0, scl=Pin(22), sda=Pin(21))
oled = SSD1306_I2C(128, 64, i2c)

# --- AFFICHAGE ---
while True:
    an, mois, jour, h, m, s, _, _ = localtime()

    oled.fill(0)
    oled.text("Horloge NTP", 5, 0)
    oled.text(f"{jour:02d}/{mois:02d}/{an}", 10, 20)
    oled.text(f"{h:02d}:{m:02d}:{s:02d}", 30, 40)
    oled.show()

    sleep(1)

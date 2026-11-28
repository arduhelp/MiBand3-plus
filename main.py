import sys
from auth import MiBand3
from cursesmenu import *
from cursesmenu.items import *
from constants import ALERT_TYPES
import time
import os

def call_immediate():
    print('Sending Call Alert')
    time.sleep(1)
    band.send_alert(ALERT_TYPES.PHONE)

def msg_immediate():
    print('Sending Message Alert')
    time.sleep(1)
    band.send_alert(ALERT_TYPES.MESSAGE)

def detail_info():
    print('MiBand')
    print('Soft revision:', band.get_revision())
    print('Hardware revision:', band.get_hrdw_revision())
    print('Serial:', band.get_serial())
    print('Battery:', band.get_battery_info())
    print('Time:', band.get_current_time())
    print('Steps:', band.get_steps())
    input('Press Enter to continue')

def custom_message():
    band.send_custom_alert(5)

def set_time_now():
    band.set_current_time()
    input('Time synced. Press Enter...')

def send_custom_msg():
    title = input("Enter Title (Sender): ")
    text = input("Enter Message: ")
    band.send_text_notification(title, text)

def push_weather():
    try:
        t = int(input("Enter temperature (e.g. 22): "))
        print("Common codes: 0: Sunny, 1: Cloudy, 2: Overcast, 3: Rain, 4: Storm, 5: Snow")
        c = int(input("Enter condition code (0-25): "))
        band.send_weather(t, c)
    except ValueError:
        print("Please enter valid numbers.")

def custom_call():
    # custom_call
    band.send_custom_alert(3)

def custom_missed_call():
    band.send_custom_alert(4)

def l(x):
    print('Realtime heart BPM:', x)

def heart_beat():
    band.start_raw_data_realtime(heart_measure_callback=l)
    input('Press Enter to continue')

def change_date():
    band.change_date()

# Перевірка на наявність аргументів перед їх викликом (хороша практика)
if len(sys.argv) < 2:
    print("Usage: python main.py <MAC_ADDR>")
    sys.exit(1)

MAC_ADDR = sys.argv[1]
print('Attempting to connect to ', MAC_ADDR)

def updateFirmware():
    fileName = input('Enter the file Name with Extension\n')
    band.dfuUpdate(fileName)

band = MiBand3(MAC_ADDR, debug=True)
band.setSecurityLevel(level="medium")

# Authenticate the MiBand
if len(sys.argv) > 2:
    if band.initialize():
        print("Initialized...")
    band.disconnect()
    sys.exit(0)
else:
    band.authenticate()

menu = CursesMenu("MiBand MAC: " + MAC_ADDR, "Select an option")
detail_menu = FunctionItem("View Band Detail info", detail_info)
call_notif = FunctionItem("Send a High Prority Call Notification", call_immediate)
msg_notif = FunctionItem("Send a Medium Prority Message Notification", msg_immediate)
msg_alert = FunctionItem("Send a Message Notification", custom_message)
call_alert = FunctionItem("Send a Call Notification", custom_call)
miss_call_alert = FunctionItem("Send a Missed Call Notification", custom_missed_call)
change_date_time = FunctionItem("Change Date and Time", change_date)
heart_beat_menu = FunctionItem("Get Heart BPM", heart_beat)
time_sync_menu = FunctionItem("Sync Time with PC", set_time_now)
text_notif_menu = FunctionItem("Send Custom Text Message", send_custom_msg)
weather_menu = FunctionItem("Send Weather Info", push_weather)
dfu_update_menu = FunctionItem("DFU Update", updateFirmware)

# У сучасних версіях curses-menu пункти додаються через список menu.items
menu.items.append(detail_menu)
menu.items.append(call_notif)
menu.items.append(msg_notif)
menu.items.append(msg_alert)
menu.items.append(call_alert)
menu.items.append(change_date_time)
menu.items.append(miss_call_alert)
menu.items.append(heart_beat_menu)
menu.items.append(time_sync_menu)
menu.items.append(text_notif_menu)
menu.items.append(weather_menu)
menu.items.append(dfu_update_menu)

menu.show()

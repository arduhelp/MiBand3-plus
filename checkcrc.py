import crc16
import os

crc = 0xFFFF
filename = "Mili_wuhan.res"

if not os.path.exists(filename):
    print(f"Error: File {filename} not found")
else:
    extension = os.path.splitext(filename)[1][1:]
    print("File size (hex):", hex(os.path.getsize(filename)))
    print("Extension:", extension)

    with open(filename, 'rb') as f: # Відкриваємо як 'rb' (read binary)
        while True:
            c = f.read(1)
            if not c:
                print("Update Over")
                break
            
            # У Python 3 'c' — це об'єкт bytes. c[0] дає його числове значення (0-255).
            cInt = c[0]
            
            crc = ((crc >> 8) | (crc << 8)) & 0xFFFF
            crc ^= (cInt & 0xff)
            crc ^= ((crc & 0xff) >> 4)
            crc ^= (crc << 12) & 0xFFFF
            crc ^= ((crc & 0xFF) << 5) & 0xFFFFFF # Виправлено маску для 24-біт

    crc &= 0xFFFF
    print("Final CRC:", crc)
    print("Byte 1 (hex):", hex(crc & 0xff))
    print("Byte 2 (hex):", hex((crc >> 8) & 0xff))

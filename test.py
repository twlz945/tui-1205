import msvcrt
import time

print(msvcrt.getwch())

while not msvcrt.kbhit():
    time.sleep(0.1)

print(msvcrt.getch() == "i".encode())

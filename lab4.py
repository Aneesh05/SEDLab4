from machine import UART
from machine import Pin
import time
import sys

uart = UART(1, baudrate=9600, tx=Pin(8), rx=Pin(9))
uart.init(bits=8, parity=None, stop=1) 
while True:
    #uart.write(b"hjdakdls\n")
    # data = uart.read()
    # print(data)

    user_msg = input("You: ")
    msg = user_msg
    uart.write(msg + "\n")
    print("(sent)\n")
    time.sleep(1)

    if uart.any():
        msg = uart.read()
        print("Received:", msg)
    time.sleep(0.1)



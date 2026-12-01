import re
import serial
import numpy as np
import matplotlib.pyplot as p

p.ion()
p.grid()

current_pos = (0, 0)

def handle_cords(line):
    if len(line)<6: return
    global current_pos
    p.cla()
    p.plot(current_pos[0], current_pos[1], 'ro')
    p.plot(10000, 10000)
    p.plot(-10000, -10000)
    p.draw()
    p.pause(0.008)

    current_pos = (current_pos[0] + line[3], current_pos[1]+line[5])
    current_pos = (current_pos[0] * 0.995, current_pos[1] * 0.995)


def get_float(input : str) -> tuple[bool, float]:
    bul = False
    res = 0
    try:
        res = float(input)
        bul = True
    except:
        bul = False
    return (bul, res)

# module.py
def runserial(name):
    with serial.Serial("/dev/ttyACM0", 9600, timeout=0.008) as port:
        while True:
            line = port.readline()
            if line:
                resu = line.decode("ISO-8859-1")
                lines = resu.strip().split(',')
                if len(lines) > 0:
                    decoded = []
                    invalid = False
                    for l in lines:
                        valid, res = get_float(l)
                        if not valid:
                            invalid = True
                            continue
                        decoded.append(res)
                    if invalid: continue
                    handle_cords(decoded)



if __name__ == "__main__":
    print("This is the module.py file.")

from gpiozero import DigitalOutputDevice, DigitalInputDevice
from time import sleep

A = DigitalOutputDevice(17)
B = DigitalOutputDevice(27)
Y = DigitalInputDevice(22, pull_up=None, active_state=True)

def read_gate(a, b):
    A.value = a
    B.value = b
    sleep(0.01)
    return Y.value
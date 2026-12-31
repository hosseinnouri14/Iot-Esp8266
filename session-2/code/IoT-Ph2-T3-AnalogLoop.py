from machine import ADC
from time import sleep

yl69 = ADC(0)

while True:
  print(yl69.read())
  sleep(1)
  

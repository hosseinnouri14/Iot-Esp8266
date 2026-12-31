from machine import Pin,ADC
from time import sleep

redLed = Pin (2 , Pin.OUT)
yellowLed = Pin (4 , Pin.OUT)
greenLed = Pin (16 , Pin.OUT)

redLed.off()
yellowLed.off()
greenLed.off()

yl69 = ADC(0)

while True:
  print(yl69.read())
  a=yl69.read()

  if a >= 1000:
    redLed.on()
  elif a >= 600:
    yellowLed.on()
  else:
    greenLed.on()
    
  sleep(1)
  
  redLed.off()
  yellowLed.off()
  greenLed.off()


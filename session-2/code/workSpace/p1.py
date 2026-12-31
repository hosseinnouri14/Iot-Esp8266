from machine import Pin
import time

redled = Pin(2 , Pin.OUT)
yellowLed = Pin(16 , Pin.OUT)
BlueLed = Pin(1 , Pin.OUT)

redled.off()
yellowLed.off()
BlueLed.off()

while True:
  
  yellowLed.on()
  redled.off()
  BlueLed.off()
  
  time.sleep(3)
  
  yellowLed.off()
  redled.on()
  BlueLed.off()
  
  time.sleep(3)

  yellowLed.off()
  redled.off()
  BlueLed.on()
  
  time.sleep(3)
  
  
  

  

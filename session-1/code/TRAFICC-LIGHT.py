from machine import Pin
import time

redled = Pin(2,Pin.OUT)
blueled = Pin(3,Pin.OUT)
yellowled = Pin(1,Pin.OUT)
  



while True:
  
  yellowled.off()
  blueled.off()
  redled.off()

  time.sleep(3)
  
  yellowled.on()
  blueled.off()
  redled.off()

  time.sleep(3)
  
  yellowled.off()
  blueled.on()
  redled.off()
  
  time.sleep(3)
  
  yellowled.off()
  blueled.off()
  redled.on()
  
  time.sleep(3)
  




from machine import Pin,ADC
from time import sleep




#yl69 = Pin(2,Pin.IN)


#print(yl69.value())


redled = Pin(14,Pin.OUT)
blueled = Pin(1,Pin.OUT)
yellowled = Pin(2,Pin.OUT)

yellowled.off()
blueled.off()
redled.off()

while True:
  
  
  yl69 = ADC(0)
  value = yl69.read()
  print(yl69.read())
  
  
  if value > 900:
    
    redled.on()
    yellowled.off()
    blueled.off()
    print("Khoshek")
    
  elif value > 400:
    
    redled.off()
    yellowled.on()
    blueled.off()
    print("Motevaset")
 
  else :
      
    redled.off()
    yellowled.off()
    blueled.on()
    print("Awlie")
    

  sleep(1)
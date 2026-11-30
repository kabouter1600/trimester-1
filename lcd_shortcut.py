from lcd_api import LcdApi
from i2c_lcd import I2cLcd
import time
import board
import adafruit_dht
from gpiozero import Button
from signal import pause

I2C_ADDR = 0x27
I2C_NUM_ROWS = 2
I2C_NUM_COLS = 16

dhtDevice = adafruit_dht.DHT11(board.D18)
lcd = I2cLcd(1, I2C_ADDR, I2C_NUM_ROWS, I2C_NUM_COLS)
temperatuur = 0
luchtvochtigheid = 0
drukknop_teller = 0
button = Button(21)

while True:
    if button.is_pressed:
        drukknop_teller += 1
        lcd.clear()
        
    


    huidige_tijd = time.strftime("%d/%m %H:%M:%S", time.localtime())

    try:
        temperatuur = dhtDevice.temperature
        luchtvochtigheid = dhtDevice.humidity

    except RuntimeError as error:
        print(error.args[0])
        continue

    except Exception as error:
        dhtDevice.exit()
        raise error
    

    if drukknop_teller == 0:
        lcd.move_to(0,0)
        lcd.putstr(huidige_tijd)
        lcd.move_to(0,1)
        lcd.putstr("temp=")
        lcd.move_to(7,1)
        lcd.putstr(str(temperatuur)) 
        lcd.move_to(12,1)
        lcd.putstr("C")
        
    elif drukknop_teller == 1:
        lcd.move_to(0,0)
        lcd.putstr(huidige_tijd)
        lcd.move_to(0,1)
        lcd.putstr("hum=")
        lcd.move_to(5,1)
        lcd.putstr(str(luchtvochtigheid))
        lcd.move_to(9,1)
        lcd.putstr("%")

    elif drukknop_teller == 2:
        lcd.move_to(0,0)
        lcd.putstr("temp=")
        lcd.move_to(7,0)
        lcd.putstr(str(temperatuur)) 
        lcd.move_to(12,0)
        lcd.putstr("C")
        lcd.move_to(0,1)
        lcd.putstr("hum=")
        lcd.move_to(5,1)
        lcd.putstr(str(luchtvochtigheid))
        lcd.move_to(9,1)
        lcd.putstr("%")

    elif drukknop_teller == 3:
        drukknop_teller = 0
    

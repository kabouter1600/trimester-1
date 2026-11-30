from lcd_api import LcdApi
from i2c_lcd import I2cLcd
import time
import board
import adafruit_dht
from gpiozero import Button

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

    huidige_tijd = time.ctime()

    try:
        temperatuur = dhtDevice.temperature
        luchtvochtigheid = dhtDevice.humidity

    except RuntimeError as error:
        print(error.args[0])
        time.sleep(2.0)
        continue

    except Exception as error:
        dhtDevice.exit()
        raise error
    
    time.sleep(2.0)

    if drukknop_teller == 0:
        lcd.putstr(huidige_tijd)
        lcd.move_to(3,1)
        lcd.putstr(str(temperatuur))
    elif drukknop_teller == 1:
        lcd.putstr(huidige_tijd)
        lcd.move_to(3,1)
        lcd.putstr(luchtvochtigheid)
    elif drukknop_teller == 2:
        lcd.putstr(temperatuur)
        lcd.move_to(3,1)
        lcd.putstr(luchtvochtigheid)
    elif drukknop_teller == 3:
        drukknop_teller = 0
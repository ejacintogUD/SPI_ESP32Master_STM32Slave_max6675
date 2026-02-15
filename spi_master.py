from machine import Pin, SPI
import time
from max6675 import MAX6675
import _thread


# Configurar SPI para MAX6675
# Velocidad típica: 100kHz a 5MHz (aquí usamos 1MHz)
spi = SPI(1, baudrate=1000000, polarity=0, phase=0, 
          sck=Pin(4), mosi=Pin(6), miso=Pin(5))

# Chip Select (CS) en GPIO 7
cs_sensor = Pin(7, Pin.OUT) # Pin para controlar el CS del MAX6675
cs_esclavo = Pin(8, Pin.OUT)  # Pin para controlar el CS del esclavo (si es necesario)

# Crear instancia del sensor MAX6675
sensor = MAX6675(spi, cs_sensor)


def leer_temperatura():
    while True:
        temp = sensor.read_temp() # Leer temperatura
        if temp is not None:
            print(f"Temperatura: {temp:.2f} °C")
        time.sleep(1)  # Esperar 1 segundo entre lecturas

def leer_esclavo():
    while True:
        cs_esclavo.value(0)  # Seleccionar el esclavo (CS LOW)
        time.sleep_us(10)  # Pequeña pausa para asegurar que el esclavo
        spi.write(b'\x55')  # Mandar comando al esclavo
        time.sleep(0.1)  # Esperar respuesta
        response = spi.read(3)  # Leer respuesta del esclavo
        cs_esclavo.value(1)  # Deseleccionar el esclavo (CS HIGH)
        print(f"Respuesta del esclavo: {response} Volts")
        time.sleep(1)

_thread.start_new_thread(leer_temperatura, ())
_thread.start_new_thread(leer_esclavo, ())


# Bucle principal
while True:
    time.sleep(1)  # Esperar 1 segundo


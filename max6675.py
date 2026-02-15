"""
Driver para MAX6675 - Sensor de temperatura con salida SPI
"""
from machine import SPI, Pin
import time

class MAX6675:
    def __init__(self, spi, cs_pin):
        """
        Inicializa el sensor MAX6675
        
        Args:
            spi: Objeto SPI ya configurado
            cs_pin: Pin de Chip Select (CS)
        """
        self.spi = spi
        self.cs = cs_pin
        self.cs.value(1)  # CS inactivo (HIGH)
        
    def read_temp(self):
        """
        Lee la temperatura del MAX6675
        
        Returns:
            Temperatura en °C (float) o None si hay error
        """
        try:
            # Seleccionar el dispositivo (CS LOW)
            self.cs.value(0)
            time.sleep_us(10)
            
            # Leer 2 bytes (16 bits)
            data = self.spi.read(2)
            
            # Deseleccionar el dispositivo (CS HIGH)
            self.cs.value(1)
            
            # Convertir bytes a entero (16 bits)
            raw = (data[0] << 8) | data[1]
            
            # Verificar bit de fallo (bit 2)
            if raw & 0x04:
                print("ERROR: Termocupla desconectada o abierta")
                return None
            
            # Extraer temperatura (bits 15-5, desplazar a derecha 5 bits)
            # Cada unidad = 0.25°C
            temp_raw = (raw >> 5) & 0x7FF  # 11 bits
            
            # Convertir a temperatura en °C
            temp_celsius = temp_raw * 0.25
            
            return temp_celsius
            
        except Exception as e:
            print(f"Error al leer temperatura: {e}")
            return None
    
    def read_temp_debug(self):
        """
        Lee la temperatura con información de debug
        """
        try:
            self.cs.value(0)
            time.sleep_us(10)
            
            data = self.spi.read(2)
            
            self.cs.value(1)
            
            raw = (data[0] << 8) | data[1]
            
            print(f"Bytes crudos: {hex(data[0])} {hex(data[1])}")
            print(f"Valor crudo (16 bits): {bin(raw)} ({hex(raw)})")
            
            if raw & 0x04:
                print("Estado: Termocupla desconectada")
                return None
            
            temp_raw = (raw >> 5) & 0x7FF
            temp_celsius = temp_raw * 0.25
            
            print(f"Temperatura cruda: {temp_raw}")
            print(f"Temperatura: {temp_celsius}°C")
            
            return temp_celsius
            
        except Exception as e:
            print(f"Error: {e}")
            return None

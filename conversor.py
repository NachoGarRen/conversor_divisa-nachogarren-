#Todas las conversiones se realizan usando EUR como moneda base

class ConversorDivisas:
    
    #Inicia el conversor con las tasas de cambio del BCE.
    #tasas_cambio = Diccionario con código_moneda: tasa (respecto a EUR)
    def __init__(self, tasas_cambio):
        self.tasas_cambio = tasas_cambio
    
    # Convierte una cantidad de una moneda a otra usando conversión cruzada.
    def convertir(self, cantidad, moneda_origen, moneda_destino):
       #Si origen es EUR: resultado = cantidad * tasa_destino
       #Si destino es EUR: resultado = cantidad / tasa_origen
       #Si ambas son no-EUR: 
       # 1. Convertir origen a EUR: eur = cantidad / tasa_origen
       # 2. Convertir EUR a destino: resultado = eur * tasa_destino
       # Fórmula simplificada: resultado = cantidad * (tasa_destino / tasa_origen)
        
        try:
            # Validar que ambas monedas existen
            if moneda_origen not in self.tasas_cambio:
                print(f"✗ Error: Moneda origen '{moneda_origen}' no encontrada")
                return None
            
            if moneda_destino not in self.tasas_cambio:
                print(f"✗ Error: Moneda destino '{moneda_destino}' no encontrada")
                return None
            
            # Si son la misma moneda, no hay conversión
            if moneda_origen == moneda_destino:
                return cantidad
            
            # Obtener tasas (respecto a EUR)
            tasa_origen = self.tasas_cambio[moneda_origen]
            tasa_destino = self.tasas_cambio[moneda_destino]
            
            cantidad_en_eur = cantidad / tasa_origen
            cantidad_final = cantidad_en_eur * tasa_destino
            return cantidad_final
            
        except ZeroDivisionError:
            print("✗ Error: Tasa de cambio inválida (división por cero)")
            return None
        except Exception as e:
            print(f"✗ Error durante la conversión: {e}")
            return None
    
    # Calcula y devuelve la tasa de conversión entre dos monedas
    def obtener_tasa_conversion(self, moneda_origen, moneda_destino):
        resultado = self.convertir(1.0, moneda_origen, moneda_destino)
        return resultado

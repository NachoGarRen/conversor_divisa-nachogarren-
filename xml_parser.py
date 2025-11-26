import xml.etree.ElementTree as ET
from config import XML_NAMESPACE

# Clase para parsear el XML del BCE y extraer información de tipos de cambio.
class ParseadorXMLBCE:
    
    def __init__(self):
        self.fecha_referencia = None
        self.tasas_cambio = {}  # Diccionario: código_moneda -> tasa
        self.xml_raw = None

      #Procesa el contenido XML y extrae fecha y tasas de cambio  
    def parsear_xml(self, xml_content):
        try:
            # Guardar XML raw para visualización
            self.xml_raw = xml_content
            
            # Parsear el XML
            root = ET.fromstring(xml_content)
            
            # El EUR siempre tiene tasa 1.0 (es la moneda base)
            self.tasas_cambio = {'EUR': 1.0}
            
            # Buscar todos los elementos Cube
            for cube in root.findall('.//default:Cube[@time]', XML_NAMESPACE):
                # Extraer fecha
                self.fecha_referencia = cube.get('time')
                print(f"Fecha de referencia encontrada: {self.fecha_referencia}")
                
                # Buscar todas las monedas dentro de este Cube
                for moneda_cube in cube.findall('default:Cube[@currency]', XML_NAMESPACE):
                    codigo_moneda = moneda_cube.get('currency')
                    tasa = float(moneda_cube.get('rate'))
                    self.tasas_cambio[codigo_moneda] = tasa
                    
            print(f"✓ Parsing completado. {len(self.tasas_cambio)} monedas cargadas.")
            return True
            
        except ET.ParseError as e:
            print(f"✗ Error al parsear XML: {e}")
            return False
        except Exception as e:
            print(f"✗ Error inesperado durante el parsing: {e}")
            return False
    
    # obtiene y devuelve el diccionario de tasas de cambio
    def obtener_tasas(self):
        return self.tasas_cambio
    
    # obtiene y devuelve fecha de referencia de los datos
    def obtener_fecha(self):
        return self.fecha_referencia
    
    # Retorna el XML original sin procesar
    def obtener_xml_raw(self):
        return self.xml_raw
    
    # Retorna lista ordenada de códigos de monedas disponibles
    def obtener_lista_monedas(self):
        return sorted(self.tasas_cambio.keys())

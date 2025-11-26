import requests
from config import BCE_XML_URL, HTTP_TIMEOUT

# Realiza una petición GET a la API del BCE para obtener el XML con tipos de cambio
def descargar_xml_bce():
    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Accept': 'text/xml,application/xml,application/xhtml+xml,text/html;q=0.9,*/*;q=0.8',
            'Accept-Language': 'es-ES,es;q=0.9,en;q=0.8',
        }
        
        print(f"Conectando a: {BCE_XML_URL}")
        
        try:
            response = requests.get(BCE_XML_URL, headers=headers, timeout=HTTP_TIMEOUT, verify=True)
        except requests.exceptions.SSLError:
            # Si falla SSL intenta sin verificar
            print("⚠ Advertencia: Verificación SSL deshabilitada debido a problemas con certificados")
            response = requests.get(BCE_XML_URL, headers=headers, timeout=HTTP_TIMEOUT, verify=False)
        
        # Verificar código de respuesta
        if response.status_code == 200:
            xml_content = response.text
            print("✓ Conexión exitosa. Datos descargados correctamente.")
            return xml_content
        else:
            print(f"✗ Error: Código de respuesta HTTP {response.status_code}")
            return None
                
    except requests.exceptions.Timeout:
        print(f"✗ Error: Tiempo de espera agotado al conectar con el BCE")
        return None
    except requests.exceptions.ConnectionError as e:
        print(f"✗ Error de conexión: No se pudo conectar al servidor del BCE")
        return None
    except Exception as e:
        print(f"✗ Ha ocurrido un error inesperado: {e}")
        return None

# Verifica conexión con el servidor, devuelve booleano
def verificar_conexion():
    xml_content = descargar_xml_bce()
    return xml_content is not None

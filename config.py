BCE_XML_URL = "https://www.ecb.europa.eu/stats/eurofxref/eurofxref-daily.xml"

APP_TITLE = "Conversor de Divisas (BCE) NGR 2DAM"
APP_WIDTH = 900
APP_HEIGHT = 700
APP_BG_COLOR = "#f5f5f5"

# Namespace del XML del BCE (necesario para el parsing)
XML_NAMESPACE = {
    'gesmes': 'http://www.gesmes.org/xml/2002-08-01',
    'default': 'http://www.ecb.int/vocabulary/2002-08-01/eurofxref'
}

# Timeout para peticiones HTTP, segundos
HTTP_TIMEOUT = 10

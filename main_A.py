# Importamos las librerias necesarias para la ejecucion del proyecto
from newspaper import Article
import gtts 

print("Iniciando el conversor de Artículo a Voz...")

# 1. ENTRADA: Preguntamos al usuario por la URL del articulo a convertir
url = input("Por favor, ingrese la URL del artículo: ")

try:
    # 2. EXTRACCIÓN: Hacemos uso de la libreria de newspaper para extraer el texto
    print("Descargando y analizando el artículo...")
    articulo = Article(url)  # Usamos la clase Article directamente
    articulo.download()
    articulo.parse()

    # Obtenemos el texto del articulo
    texto_articulo = articulo.text

    # Comprobamos si el articulo introducido tiene texto
    if not texto_articulo:
        print("ERROR: No se pudo extraer texto del artículo. Por favor, verifique la URL e intente nuevamente.")
    
    else:
        # 3. CONVERSIÓN: Hacemos uso de la libreria gtts para convertir el texto
        print("Convirtiendo texto a audio... Esto puede tardar un momento.")

        # Llamamos a la función que convierte el texto a audio en español
        audio = gtts.gTTS(texto_articulo, lang='es')

        # 4. SALIDA: Guardamos el audio generado en un archivo mp3.
        audio.save('articulo_audio.mp3')

        print("El artículo ha sido convertido a audio y guardado como 'articulo_audio.mp3'")

except Exception as e:
    print(f"ERROR: Ocurrió un problema al procesar el articulo. Detalles del error: {e}")
    print("Por favor, verifique la URL e intente nuevamente.")

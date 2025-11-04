# Importamos las librerias necesarias
from newspaper import Article
import gtts 
import os
import re


print("Iniciando el conversor de Artículo a Voz...")

# 1. ENTRADA: Preguntamos al usuario por la URL del articulo a convertir
url = input("Por favor, ingrese la URL del artículo: ")

# Definimos el nombre del archivo de salida
nombre_final = 'articulo_audioV2.mp3'


try:
    # 2. EXTRACCIÓN: Descargamos y analizamos el articulo
    print("Descargando y analizando el artículo...")
    articulo = Article(url)
    articulo.download()
    articulo.parse()

    # Obtenemos el texto del articulo
    texto_articulo = articulo.text

    # Comprobamos si el articulo introducido tiene texto
    if not texto_articulo:
        print("ERROR: No se pudo extraer texto del artículo. Por favor, verifique la URL e intente nuevamente.")
    
    else:
        print("Procesando texto con Expresiones Regulares...")
        
        # Dividimos el texto por . ! o ? (manteniendo los delimitadores)
        frases_brutas = re.split(r'([.!?])', texto_articulo)
        
        # Volvemos a unir el texto con su puntuación
        frases = []
        # Iteramos sobre toda la lista, de 2 en 2
        for i in range(0, len(frases_brutas), 2):
            frase_combinada = ""
            if i + 1 < len(frases_brutas):
                # Es un par texto + puntuación (ej. "Hola" + ".")
                frase_combinada = (frases_brutas[i] + frases_brutas[i+1]).strip()
            else:
                # Es el último trozo de texto (ej. "Adios")
                frase_combinada = frases_brutas[i].strip()
            
            # CORRECCIÓN: Filtramos frases vacías Y frases que solo
            # contengan puntuación (lo que causa el error de gtts)
            if frase_combinada and re.search(r'[a-zA-Z0-9]', frase_combinada):
                frases.append(frase_combinada)

        # Inicializamos bucle de conversión (abrimos el archivo en modo binario)
        with open(nombre_final, 'wb') as f:
            for i, frase in enumerate(frases):
                
                # Procesamos cada frase
                print(f"Procesando frase {i + 1} de {len(frases)}")

                # Convertimos la frase a audio
                tts = gtts.gTTS(frase, lang='es')

                # Escribimos los bytes de audio directamente al archivo
                tts.write_to_fp(f)

        print(f"El artículo ha sido convertido a audio y guardado como '{nombre_final}'")


except Exception as e:
    print(f"ERROR: Ocurrió un problema al procesar el articulo. Detalles del error: {e}")
    print("Por favor, verifique la URL e intente nuevamente.")
    
    # Limpieza: Si el script falla, borramos el archivo incompleto
    if os.path.exists(nombre_final):
        os.remove(nombre_final)
        print(f"Se ha eliminado el archivo incompleto: {nombre_final}")
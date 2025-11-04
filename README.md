# 🗣️ Python Text to Voice  

Este repositorio contiene un proyecto práctico en **Python** que convierte artículos web en **archivos de audio MP3** mediante la extracción de texto y su conversión a voz con **gTTS**.  
Se han desarrollado dos versiones del script, incorporando mejoras en la segmentación del texto y manejo de errores.

--- 

# 🧩 Estructura del proyecto

## Archivo | Descripción

* **main_A.py** - Versión inicial. Convierte directamente el texto del artículo en un único archivo de audio.
* **main_B.py** - Versión mejorada. Segmenta el texto con expresiones regulares para una narración más fluida y robusta.
* **README.md** - Documentación del proyecto.

--- 

# 💡 Objetivos del proyecto

1. Desarrollar una herramienta sencilla de **accesibilidad auditiva**.  
2. Aplicar librerías de **procesamiento de texto** y **síntesis de voz**.  
3. Experimentar con mejoras de **rendimiento y segmentación** del texto.  
4. Fomentar el aprendizaje práctico de **Python** en un contexto funcional.  

--- 

# ⚙️ Dependencias

Instala las librerías necesarias antes de ejecutar los scripts:

```bash
pip install newspaper3k gTTS
```

--- 

# ⚠️ Solución de problemas de dependencias

Si **newspaper3k** falla al ejecutarse (mostrando un error relacionado con *lxml.html.clean*), se debe a una incompatibilidad de versiones con una de sus dependencias.

La solución es instalar el complemento **html_clean** manualmente:

```bash
pip install "lxml[html_clean]"
```

--- 

# 🚀 Ejecución del programa

## 🧱 Versión A

Conversión directa de texto a voz.

```bash
python main_A.py
```

📤 **Salida esperada:**  
El artículo ha sido convertido a audio y guardado como **'articulo_audio.mp3'**

---

## ⚡ Versión B

Incluye procesamiento adicional con **expresiones regulares** para dividir el texto en frases más naturales antes de convertirlo a voz.

```bash
python main_B.py
```

📤 **Salida esperada:**  
El artículo ha sido convertido a audio y guardado como **'articulo_audioV2.mp3'**

--- 

# 🧠 Tecnologías empleadas

## Librería | Función principal

* **Newspaper3k** - Extracción y análisis del texto desde una URL.  
* **gTTS (Google Text-to-Speech)** - Conversión del texto a voz en idioma español.  
* **Regex (re)** - División y limpieza de frases para una lectura más natural.  
* **os** - Manejo del sistema de archivos y control de errores.  

--- 

# 🧩 Ejemplo práctico

```bash
Por favor, ingrese la URL del artículo:
https://www.ejemplo.com/articulo-prueba
```

📤 **Resultado:**  
Un archivo de audio narrando el contenido del artículo se guardará automáticamente en el mismo directorio.

--- 

# 📚 Recursos recomendados  

- [Documentación Newspaper3k](https://newspaper.readthedocs.io/en/latest/)  
- [Google Text-to-Speech (gTTS)](https://pypi.org/project/gTTS/)  
- [Expresiones Regulares en Python](https://docs.python.org/es/3/library/re.html)  
- [Documentación oficial de Python](https://docs.python.org/es/3/)  

--- 

✍️ **Autor:** Christian Abad González  
🎓 *Ingeniería en Sistemas Audiovisuales y Multimedia – URJC*  
📅 **Año:** 2025  
📎 **GitHub:** [cabaddgonzalez](https://github.com/cabaddgonzalez)  

--- 

🪶 *Proyecto educativo orientado a la accesibilidad digital y la experimentación con procesamiento de lenguaje natural.*

import re #importación de re, el cual sirve para expesiones regulares
from pathlib import Path #importamos path para leer documentos
documento = Path('texto_maestro.txt') #abrimos el txt como

#regex de correos \w+?\.?\w+@\w+\.\w+
#regex de números de teléfono \-?\(?999\s?-?\)?\s?\d+\s?\-?\s?\w+
#regex de fechas aun falta pulir =\d+?\w+?\/?\-?\w+?\d+?\/?\-?\w+?\d+\-?\/?\w+?\d+? 
#regex curp =[A-Z]{4}[0-9]{6}[HM]{1}[A-Z]{5}[0-9]{2}
#regex rfc= [A-Z]{4}[0-9]{6}[A-Z]{1}[0-9]{2}
#regex de fechas con / = \d+\/\d+\/\d+
#regex de fechas con - = \d{4}\-\d{2}\-\d{2}
#regex error = (?i)^.*\berror\b.*$    la (?i) es para quitar el sensitive case y \b para decir que ahí acaba la palabra
#regex de encabezados= ^[A-ZÁÉÍÓÚ0-9]+(?:\s+[A-ZÁÉÍÓÚ0-9]+)+(?!\.)$  el ?: agrupa los espacios, el ?! ignora algo, y donde está
#el ?: se debe poner parentesis para que se vaya repitiendo el patrón





























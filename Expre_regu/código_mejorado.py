import re #importación de re, el cual sirve para expesiones regulares
from pathlib import Path #importamos path para leer documentos
ruta_documento = Path('texto_maestro.txt') #indicar donde se encuentra el txt
contenido_documento = ruta_documento.read_text(encoding="utf-8") #leer el documento

def buscador():
    print("\n")
    print("Buscador que usa expresiones regex")#
    print("1 = Buscar encabezados de sección")
    print("2 = Buscar fechas válidas") #
    print("3 = Correos electrónicos") #
    print("4 = Buscar números de teléfono de Yucatán") #
    print("5 = Buscar identificadores alfanuméricos")
    print("6 = Buscar Lineas con palabras repetidas")
    print("7 = Buscar RFC y CURP") #
    print("8 = Buscar Errores del sistema") #
    print("9 = Salir del programa") #


while(True):
    buscador()
    valor_de_seleccion = int(input("\nSeleccione la opción que desea ejecutar: ")) #seleccionar

#---------------------------------------------------------------------------------------------------------------------------
    if valor_de_seleccion == 1: #Buscar encabezados
        print("------------------------------------------------")
        print("""
Regex a usar: ^[A-ZÁÉÍÓÚ()0-9]+(?:\s+[A-ZÁÉÍÓÚ()0-9]+)+(?!\.)$
Extraer únicamente los encabezados que:

-Estén en MAYÚSCULAS
-Contengan 2 o más palabras
-Puedan tener múltiples espacios entre palabras
-NO terminen en punto

^                         -> Marca inicio de la línea
[A-ZÁÉÍÓÚ()0-9]+          -> Primera palabra en MAYÚSCULAS de A - Z, permite acentos, y del 0 al 9
(?:\s+[A-ZÁÉÍÓÚ()0-9]+)+ -> El ?: agrupa los espacios permitiendo uno o mas, y permite mas palabra de A-Z con acentos y números, está entre parentesis porque es para que se repita esta estructura
(?!\.)                   -> El ?! Es para ignorar en este caso el punto
$                         -> Fin de línea


Ejemplos de coincidencias correctas

-NOTICIA INSTITUCIONAL TECNM CAMPUS PROGRESO
-IDENTIFICADORES DE SISTEMA GENERADOS ALEATORIAMENTE
-CONTACTO INSTITUCIONAL Y NO TAN OFICIAL
-GRUPO SEXTO SEMESTRE
-DESARROLLO DE LA ACTIVIDAD (CRÓNICA DE UN DESASTRE ANUNCIADO)
-OBSERVACIONES Y ANOMALÍAS DETECTADAS


Ejemplos que NO deben coincidir

-La actividad se realizó el 01/02/2025
-GRUPO SEXTO SEMESTRE - LENGUAJES AUTÓMATAS I
-Fin del comunicado.
-ACTIVIDAD.
-SEMESTRE 2025-02
""")
        print("\nBuscando encabezados de sección...")

        regex = r"^[A-ZÁÉÍÓÚ()0-9]+(?:\s+[A-ZÁÉÍÓÚ()0-9]+)+(?!\.)$"
        almacenar_frase = re.findall(regex, contenido_documento, re.MULTILINE)
        total_almacenar_frase = len(almacenar_frase)
        print(f"\n {almacenar_frase}")
        print(f"El número total de coincidencias es de {total_almacenar_frase}")
        print("-------------------------------------------------")

#---------------------------------------------------------------------------------------------------------------------------


    elif valor_de_seleccion == 2: #buscar fechas válidas
        print("------------------------------------------------------------------------")
        print("""
Regex a usar: 
              
Formato DD/MM/YYYY  ->  \d+\/\d+\/\d
Formato YYYY-MM-DD  ->  \d{4}\-\d{2}\-\d{2}

Extraer todas las fechas válidas en los formatos:

- DD/MM/YYYY
- YYYY-MM-DD

Las fechas pueden aparecer en cualquier parte del texto.


Patrón 1
\d+        -> Varios Digitos
\/         -> Busca barra lateral

Patrón 2
\d{4}      -> Buscar 4 dígitos
\-         -> Para que busque guión
\d{2}      -> Buscar 2 dígitos

Ejemplos de coincidencias correctas

- 01/02/2025
- 28/02/2023
- 30/03/2022

Ejemplos que NO deben coincidir

- 1/2/25
- 2025/02/01
- 15-10-2022
""")
        
        regex = r"\d+\/\d+\/\d+"
        regex2 = r"\d{4}\-\d{2}\-\d{2}"

        print("\nBuscando fechas válidas:")

        almacenar_frase = re.findall(regex,contenido_documento)
        almacenar_frase2 = re.findall(regex2,contenido_documento)

        total_almacenar_frase = len(almacenar_frase)
        total_almacenar_frase2 = len(almacenar_frase2)

        print(f"\n {almacenar_frase}")
        print(f"Número de coincidencias totalescon el formato DD/MM/YYYY: {total_almacenar_frase}")

        print(f"\n {almacenar_frase2}")
        print(f"Número de coincidencias totalescon el formato YYYY-MM-DD: {total_almacenar_frase2}")
        print("------------------------------------------------------------------------")

#---------------------------------------------------------------------------------------------------------------------------


    elif valor_de_seleccion == 3: #buscar correos
        print("------------------------------------------------------------------------")
        print("""
Regex a usar: \w+?\.?\w+@\w+\.\w+

Extraer todos los correos electrónicos válidos que:

- Tengan un solo @
- Dominio con TLD (.com, .mx, .org, etc.)
- No contengan espacios
- Puedan aparecer en cualquier parte del texto


Explicación detallada del patrón

\w+?        -> Buscar cualquier caracter
\.?         -> Puede haber un punto despúes de la palabra
\w+         -> Uno o más caracteres adicionales en el usuario
@            -> @ obligatorio
\w+         -> Cualquier caracter, el cual es el nombre del dominio
\.          -> Punto literal antes del TLD
\w+         -> TLD (com, mx, org, etc.)


Ejemplos de coincidencias correctas

- difusion@tecnm.mx
- progreso@tecnm.mx
- lenguajes.automatas@tecnm.mx


Ejemplos que NO deben coincidir

- soporte@tecnm   
- usuario@@dominio.com
- usuario @dominio.com
""")
        
        print("\nBuscando correos...")
        regex = r"\w+?\.?\w+@\w+\.\w+" #así se coloca el regex correos eléctronicos
        almacenar_frase = re.findall(regex, contenido_documento) #re.findall busca todas las concidencias
        total_almacenar_frase = len(almacenar_frase)
        print(f"\n{almacenar_frase}")
        print(f"Número de coincidencias totales: {total_almacenar_frase}")
        print("------------------------------------------------------------------------")


#---------------------------------------------------------------------------------------------------------------------------


    elif valor_de_seleccion == 4: #buscar numeros yucatán
        print("------------------------------------------------------------------------")
        print("""
Regex a usar: \-?\(?999\s?-?\)?\s?\d+\s?\-?\s?\w+

Extraer números telefónicos que:

- Contengan exactamente 10 dígitos
- Inicien obligatoriamente con la LADA 999 (Yucatán)
- Puedan incluir espacios, guiones o paréntesis
- Puedan aparecer en cualquier parte del texto


Explicación detallada del patrón

\-?            -> Puede tener guion
\(?            -> Puede tener parentesis
999             -> LADA
\s?-?\)?      -> Espacio, guion, paréntesis y  opcional
\s?\d+        -> Espacio opcional y uno o más dígitos
\s?\-?        -> Espacio opcional y guion opcional
\s?\w+        -> Espacio opcional y uno o más caracteres 


Ejemplos de coincidencias correctas

- (999) 312-4455
- 999 312 4455
- 999-312-4455
- 9993124455


Ejemplos que NO deben coincidir

- (998) 555-1212       
- 999-312-445          
- 999-312-44555        
- 999-ABC-1234         
""")

        print("\nBuscando números de Yucatán...")

        regex = r"\-?\(?999\s?-?\)?\s?\d+\s?\-?\s?\w+" #así se coloca el regex teléfonos de yucatán
        almacenar_frase = re.findall(regex, contenido_documento) #re.findall busca todas las concidencias
        total_almacenar_frase = len(almacenar_frase)
        print(f"\n{almacenar_frase}")
        print(f"Número de coincidencias totales: {total_almacenar_frase}")
        print("------------------------------------------------------------------------")

#---------------------------------------------------------------------------------------------------------------------------


    elif valor_de_seleccion == 5: #buscar identificadores alfanuméricos
        print("------------------------------------------------------------------------")
        print("""
Regex a usar: \\b(?=[A-Za-z0-9]{8,12}\\b)(?=.*[A-Za-z])(?=.*[0-9])[A-Za-z0-9]{8,12}\w

Extraer identificadores que:

- Contengan letras y números
- Tengan una longitud entre 8 y 12 caracteres
- Aparezcan como valores independientes (no palabras completas)


Explicación detallada del patrón

\\b                               -> Limite de palabra
(?=[A-Za-z0-9]{8,12}\b)          -> identificador de 8 y 12 caracteres, ?= es para verificar la condición que sigue, en este caso las letras y numeros
(?=.*[A-Za-z])                     -> Debe tener al menos una letra, cuando se pone ?=.* es que cumpla la condición, con cualquier cantidad de cualquier caracter
(?=.*[0-9])                        -> Debe contener al menos un número, debe cumplir con la condición de que sea cualquier cantidad de algún caracter, en este caso numeros
[A-Za-z0-9]{8,12}                  -> Entre {8,12} caracteres
\w                                 -> Cualquier caracter


Ejemplos de coincidencias correctas

- SYS2025TEMP
- PROG123456
- TEST789ABC

Ejemplos que NO deben coincidir

- ID_ALUMNO_01   
- usuario@dominio.com   
- 9993124455      
""")
        
        print("\nBuscando identifiacadores alfanumericos")
        regex = r"\b(?=[A-Za-z0-9]{8,12}\b)(?=.*[A-Za-z])(?=.*[0-9])[A-Za-z0-9]{8,12}\w" #así se coloca el regex de alfanumericos
        almacenar_frase = re.findall(regex, contenido_documento) #re.findall busca todas las concidencias
        total_almacenar_frase = len(almacenar_frase)
        print(f"\n{almacenar_frase}")
        print(f"Número de coincidencias totales: {total_almacenar_frase}")


        print("------------------------------------------------------------------------")


#---------------------------------------------------------------------------------------------------------------------------





    elif valor_de_seleccion == 6: #Lineas con palabras repetidas
        print("------------------------------------------------------------------------")
        print("""
Regex a usar: (?i)^.*\\b\w+\\b.*\\b\w+\\b.*$

Extraer líneas completas donde:

- Una palabra se repita dentro de la misma línea
- No necesariamente de forma consecutiva
- Ignorando mayúsculas/minúsculas


Explicación detallada del patrón

(?i)           -> Insensivite case
^              -> Inicio de la línea
.*             -> Coincide con cualquier cantidad de caracteres antes de la primera palabra
\\b\w+\\b      -> Coincide con una palabra completa
.*             -> Coincide con cualquier cantidad de caracteres
\\b\\w+\\b      -> Coincide con otra palabra que sea la misma que la anterior
.*$            -> Coincide con cualquier cantidad de caracteres hasta el final de la línea


Ejemplos de coincidencias correctas

- "La actividad fue tan repetitiva que la palabra actividad se repetía en cada actividad realizada durante la actividad."
- "El sistema reportó un error al intentar procesar el error anterior, creando una pila de errores que se asemeja a una torre de Pisa digital."


Ejemplos que NO deben coincidir

- "Difusión: difusion@tecnm.mx
- SYS2025TEMP 
- PROG123456
- TEST789ABC
""")

        print("\nBuscando lineas con palabras repetidas")
        regex = r"(?i)^.*\b\w+\b.*\b\w+\b.*$" #así se coloca el regex de palabras repetidas
        almacenar_frase = re.findall(regex, contenido_documento,re.MULTILINE) #re.findall busca todas las concidencias
        total_almacenar_frase = len(almacenar_frase)
        print(f"\n{almacenar_frase}")
        print(f"Número de coincidencias totales: {total_almacenar_frase}")



        print("------------------------------------------------------------------------")



#---------------------------------------------------------------------------------------------------------------------------


    elif valor_de_seleccion == 7: #buscar Buscar RFC y CURP
        print("""
Regex a usar para CURP:
[A-Z]{4}[0-9]{6}[HM]{1}[A-Z]{5}[0-9]{2}

Regex a usar para RFC:
[A-Z]{4}[0-9]{6}[A-Z]{1}[0-9]{2}


Explicación del regex CURP

[A-Z]{4}      -> 4 letras mayúsculas
[0-9]{6}      -> 6 dígitos
[HM]{1}       -> Sexo
[A-Z]{5}      -> 5 letras mayúsculas
[0-9]{2}      -> 2 dígitos


Explicación del regex RFC

[A-Z]{4}      -> 4 letras mayúsculas
[0-9]{6}      -> 6 dígitos
[A-Z]{1}      -> 1 carácter
[0-9]{2}      -> 2 dígitos


Ejemplos de CURP válidas

- BAJC950101HYNSRS09
- CAGD960202MYNLND00
- CAEL970303MYKSSA01


Ejemplos de RFC válidos

- BAJC950101H23
- CAGD960202M45
- CAEL970303T67


Ejemplos que NO deben coincidir

- MORU820101        
- XEXX010101MXXX000 
- BAJC950101H2      
""")

        
        regex = r"[A-Z]{4}[0-9]{6}[HM]{1}[A-Z]{5}[0-9]{2}" #así se coloca el regex de las curp
        regex2 = r"[A-Z]{4}[0-9]{6}[A-Z]{1}[0-9]{2}" #así se coloca el regex del rfc
        almacenar_frase1 = re.findall(regex, contenido_documento) #re.findall busca todas las concidencias
        almacenar_frase2 = re.findall(regex2, contenido_documento)
        total_almacenar_frase = len(almacenar_frase1) #cuenta cantidad de elementos 
        total_almacenar_frase2 = len(almacenar_frase2)
        
        print("\nBuscando CURPS...")
        print(f"\n{almacenar_frase1}")
        print(f"Número de coincidencias totales: {total_almacenar_frase}")
        
        print("\nBuscando RFC...")
        print(f"\n{almacenar_frase2}")
        print(f"Número de coincidencias totales: {total_almacenar_frase2}")

#---------------------------------------------------------------------------------------------------------------------------


    elif valor_de_seleccion == 8: #buscar Buscar Error
        print("""
Regex a usar:
(?i)^.*\\berror\\b.*$

Extraer líneas completas que:

- Contengan la palabra ERROR


(?i)        -> Activar case-insensitive
^           -> Inicio de la línea
.*          -> Cualquier carácter
\\b         -> Límite de palabra
error       -> Palabra a buscar
\\b         -> Límite de palabra
.*          -> Cualquier carácter después de la palabra
$           -> Fin de la línea


Ejemplos que deben coincidir

- Se recibió también una línea misteriosa: "El sistema reportó un error al intentar procesar el error anterior, creando una pila de errores que se asemeja a una torre de Pisa digital.


Ejemplos que NO deben coincidir

- terror detectado
- errores múltiples
""")
        
        regex = r"(?i)^.*\berror\b.*$"
        almacenar_frase = re.findall(regex, contenido_documento, re.MULTILINE)
        total_almacenar_frase = len(almacenar_frase)

        print("\nBuscando la palabra Error tanto en mayúsculas como en minúsculas")
        print(f"\n{almacenar_frase}")
        print(f"Número de coincidencias totales: {total_almacenar_frase}")
        



    elif valor_de_seleccion == 9:
        regex = r"\b\w(\w)"
        almacenar_frase = re.findall(regex, contenido_documento)
        total_almacenar_frase = len(almacenar_frase)

        
        print(f"\n{almacenar_frase}")
        print(f"Número de coincidencias totales: {total_almacenar_frase}")
        

#---------------------------------------------------------------------------------------------------------------------------

    elif valor_de_seleccion == 9: #salir del programa
        print("Saliendo del programa...")
        break





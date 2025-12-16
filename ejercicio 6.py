""""
Vamos a trabajar con una base de datos musical, en concreto, con la lista de canciones con más semanas en el número uno de las 
listas de España. Dicha información la podemos encontrar en la tabla de:
https://es.wikipedia.org/wiki/Anexo:Sencillos_n%C3%BAmero_uno_en_Espa%C3%B1a#Canciones_con_m%C3%A1s_semanas_en_el_n%C3%BAmero_uno.
La idea es hacer una aplicación para extraer resultados e indicadores de la misma. A grandes rasgos, esto implica una serie de 
destrezas ya aprendidas
1.Identificar los registros
2.Diseñar la tabla
3.Crear la base de datos
4.Introducir los datos
5.Hacer las consultas pertinentes
TAREAS (parte 1)
-Crear la base de datos
-Crear la tabla
-Añadir una columna nueva con el campo IDIOMA
-Añadir una columna nueva con el campo CONTINENTE
-Insertar todos los datos
CONSIDERACIONES
Se considera como 'artista' al artista principal, el que sale en primer lugar.
Se considera como 'año' el primer año en el que fue número uno.
Se consideran los idiomas español, inglés, alemán, sueco, portugués y francés.
Se consideran los continentes Europa, Asia, África, América del Norte, América del Sur y Oceanía.
Un año tiene 52 semanas.
Se pueden añadir más columnas o actualizar los datos de forma que, sin alterar el resultado, el alumno encuentre más facilidad
para obtener la respuesta correcta.
"""
import sqlite3

conn = sqlite3.connect("canciones_numero1.db")
c = conn.cursor()

c.execute("DROP TABLE IF EXISTS canciones")

c.execute("""
CREATE TABLE canciones (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    tema TEXT NOT NULL,
    artista TEXT NOT NULL,
    año INTEGER NOT NULL,
    semanas INTEGER NOT NULL,
    pais TEXT NOT NULL,
    idioma TEXT,
    continente TEXT
)
""")

pais_continente = {
    "España": "Europa",
    "Puerto Rico": "América del Norte",
    "Estados Unidos": "América del Norte",
    "Venezuela": "América del Sur",
    "Colombia": "América del Sur",
    "Canadá": "América del Norte",
    "Reino Unido": "Europa",
    "Suecia": "Europa",
    "Francia": "Europa",
    "Portugal": "Europa",
    "Guyana": "América del Sur",
    "Brasil": "América del Sur",
    "Argentina": "América del Sur",
    "Alemania": "Europa",
    "Cuba": "América del Norte",
}

idiomas = {
    "Colgando en tus manos": "español",
    "Despacito": "español",
    "You're the One That I Want": "inglés",
    "Bailando": "español",
    "El perdón": "español",
    "Sorry": "inglés",
    "Waka Waka (Esto es África)": "inglés",
    "Tusa": "español",
    "Si antes te hubiera conocido": "español",
    "Gimme Hope Jo'anna": "inglés",
    "On the Floor": "inglés",
    "Voyage, Voyage": "francés",
    "Yo te esperaré": "español",
    "Ai Se Eu te Pego": "portugués",
    "Candle in the Wind": "inglés",
    "Quevedo: BZRP Music Sessions, Vol. 52": "español",
    "La bicicleta": "español",
    "Lambada": "portugués",
    "Duele el corazón": "español",
    "Mambo No. 5": "alemán",
    "Loca": "español",
    "Always on My Mind": "inglés",
    "La gozadera": "español",
    "Infinity": "inglés",
    "Te voy a esperar": "español",
    "The Final Countdown": "sueco",
}

datos = [
    ("Colgando en tus manos", "Carlos Baute", 2009, 27, "Venezuela"),
    ("Despacito", "Luis Fonsi", 2017, 26, "Puerto Rico"),
    ("You're the One That I Want", "John Travolta", 1978, 20, "Estados Unidos"),
    ("Bailando", "Enrique Iglesias", 2014, 20, "España"),
    ("El perdón", "Enrique Iglesias", 2015, 18, "España"),
    ("Sorry", "Justin Bieber", 2015, 17, "Canadá"),
    ("Waka Waka (Esto es África)", "Shakira", 2010, 17, "Colombia"),
    ("Tusa", "Karol G", 2019, 16, "Colombia"),
    ("Si antes te hubiera conocido", "Karol G", 2024, 16, "Colombia"),
    ("Gimme Hope Jo'anna", "Eddy Grant", 1988, 15, "Guyana"),
    ("On the Floor", "Jennifer López", 2011, 15, "Estados Unidos"),
    ("Voyage, Voyage", "Desireless", 1987, 15, "Francia"),
    ("Yo te esperaré", "Cali y El Dandee", 2012, 15, "Colombia"),
    ("Ai Se Eu te Pego", "Michel Teló", 2011, 14, "Brasil"),
    ("Candle in the Wind", "Elton John", 1987, 14, "Reino Unido"),
    ("Quevedo: BZRP Music Sessions, Vol. 52", "Bizarrap", 2022, 13, "Argentina"),
    ("La bicicleta", "Carlos Vives", 2016, 13, "Colombia"),
    ("Lambada", "Kaoma", 1989, 13, "Brasil"),
    ("Duele el corazón", "Enrique Iglesias", 2016, 12, "España"),
    ("Mambo No. 5", "Lou Bega", 1999, 12, "Alemania"),
    ("Loca", "Shakira", 2010, 12, "Colombia"),
    ("Always on My Mind", "Pet Shop Boys", 1988, 11, "Reino Unido"),
    ("La gozadera", "Gente de Zona", 2015, 11, "Cuba"),
    ("Infinity", "Guru Josh", 1990, 10, "Reino Unido"),
    ("Te voy a esperar", "Juan Magán", 2012, 10, "España"),
    ("The Final Countdown", "Europe", 1987, 10, "Suecia"),
]

for tema, artista, año, semanas, pais in datos:
    idioma = idiomas.get(tema, None)
    continente = pais_continente.get(pais, None)
    c.execute("""
        INSERT INTO canciones (tema, artista, año, semanas, pais, idioma, continente)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (tema, artista, año, semanas, pais, idioma, continente))

conn.commit()

print("Top 3 canciones con más semanas:")
for row in c.execute("SELECT tema, artista, semanas FROM canciones ORDER BY semanas DESC LIMIT 3").fetchall():
    print(row)

print("\nCanciones por idioma:")
for row in c.execute("SELECT idioma, COUNT(*) FROM canciones GROUP BY idioma").fetchall():
    print(row)

print("\nCanciones por región (NA y SA):")
for row in c.execute("SELECT continente, COUNT(*) FROM canciones WHERE continente IN ('América del Norte','América del Sur') GROUP BY continente").fetchall():
    print(row)

print("\nPaís con más canciones:")
print(c.execute("SELECT pais, COUNT(*) as total FROM canciones GROUP BY pais ORDER BY total DESC LIMIT 1").fetchone())

print("\nCanciones de Europa en idioma distinto al inglés:")
for row in c.execute("SELECT tema, artista, idioma FROM canciones WHERE continente='Europa' AND idioma!='inglés'").fetchall():
    print(row)

print("\nPromedio de semanas por continente:")
for row in c.execute("SELECT continente, AVG(semanas) FROM canciones GROUP BY continente").fetchall():
    print(row)

query = """
SELECT idioma,
       COUNT(*) AS total_canciones,
       GROUP_CONCAT(tema, ', ') AS canciones
FROM canciones
WHERE año > 2010
GROUP BY idioma
"""

print("Canciones recientes (>2010) agrupadas por idioma:\n")
for row in c.execute(query).fetchall():
    print(row)

conn.close()
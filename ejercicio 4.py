"""
Queremos hacer una base de datos de nuestros amigos y sus gustos musicales, así que vamos a crear un formulario para pedirles una serie de datos a través de nuestra tablet, ya que nuestro programa está ejecutándose en local... pero resulta que la parte de la pantalla donde se ponen las mayúsculas se ha estropeado por lo que solo pueden escribir en minúsculas, así que debemos tratar la información que nos entre por teclado para que se guarde de forma correcta. En lo que respecta a los datos personales, les preguntaremos:
Nombre y apellidos (en mayúsculas, la primera letra de cada palabra)
DNI
Población (en mayúsculas, la primera letra de cada palabra)
País (Todo en mayúsculas)
Como no nos fiamos mucho de nuestros compañeros, hay ciertos campos, como el DNI, que tendremos que comprobar que han puesto la letra y no solo el número, además de asegurarnos que han introducido un valor alfanumérico de 9 caracteres.
Por otra parte, queremos saber cuál es su canción favorita, a qué grupo pertenece y cuál es el estilo musical que interpretan. Para que destaque más, el estilo debería guardarse todo en mayúsculas.
Ambas informaciones deben ir en clases diferentes pero, para relacionarlo todo y facilitarnos la programación de filtros en un futuro; deberemos crear una clase que herede de ambas y definir un método para mostrar por pantalla -de la forma más clara posible- los datos introducidos por nuestro compañero.
Hay que desarrollar software cuya interacción con el humano sea lo más transparente posible, en un lenguaje perfectamente entendible por este y 'humanizar' en la medida de lo posible las interfaces humano-máquina.
"""

class persona:
    def __init__(self, nombre, dni, poblacion, pais):
        self.nombre = nombre.title()
        self.dni = self.validar_dni(dni)
        self.poblacion = poblacion.title()
        self.pais = pais.upper()
    
    def validar_dni(self, dni):
        if len(dni) == 9 and dni[:-1].isdigit() and dni[-1].isalpha():
            return dni.upper()
        else:
            raise ValueError("dni no válido. Debe contener 8 números y 1 letra.")
    
class gustos_musicales:
    def __init__(self, cancion, grupo, estilo):
        self.cancion = cancion.title()
        self.grupo = grupo.title()
        self.estilo = estilo.upper()

class compañero(persona, gustos_musicales):
    def __init__(self, nombre, dni, poblacion, pais, cancion, grupo, estilo):
        persona.__init__(self, nombre, dni, poblacion, pais)
        gustos_musicales.__init__(self, cancion, grupo, estilo)
    
    def mostrar_informacion(self):
        info = (
            f"Nombre: {self.nombre}\n"
            f"DNI: {self.dni}\n"
            f"Población: {self.poblacion}\n"
            f"País: {self.pais}\n"
            f"Canción Favorita: {self.cancion}\n"
            f"Grupo: {self.grupo}\n"
            f"Estilo Musical: {self.estilo}"
        )
        return info

base_de_datos = []
for i in range(1, 101):
    print(f"\n--- Compañero {i} ---")
    nombre = input("Introduce tu nombre y apellidos: ")
    while True:
        dni = input("Introduce tu DNI: ")
        try:
            temp = persona(nombre, dni, "temp", "temp")
            dni = temp.dni 
            break
        except ValueError as e:
            print(f"❌ {e} Inténtalo de nuevo.")
    poblacion = input("Introduce tu población: ")
    pais = input("Introduce tu país: ")
    cancion = input("Introduce tu canción favorita: ")
    grupo = input("Introduce el grupo de la canción: ")
    estilo = input("Introduce el estilo musical: ")
    nuevo = compañero(nombre, dni, poblacion, pais, cancion, grupo, estilo)
    base_de_datos.append(nuevo)
    if input("¿Quieres añadir otro compañero? (s/n): ").lower() != 's':
        break
x = 0
for compañero in base_de_datos:
    x += 1
    print(f"---principio del compañero {x}---")
    print(compañero.mostrar_informacion())
    print(f"--- Fin del compañero {x} ---")

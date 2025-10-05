import sqlite3


#conecto a la base de dato
conexion = sqlite3.connect("personas.db")
cursor = conexion.cursor()

#creo la tabla si no exist
cursor.execute("""
CREATE TABLE IF NOT EXISTS personas (
    id INTEGER PRIMARY KEY,
    nombre VARCHAR(255),
    direccion VARCHAR(255),
    telefono VARCHAR(255),
    email VARCHAR(255),
    fecha_nacimiento DATE
);
""")



#verifico si ya hay datos cargado
cursor.execute("SELECT COUNT(*) FROM personas;")
conteo = cursor.fetchone()[0]

if conteo == 0:
    with open("personas_desordenadas.sql", "r", encoding="utf-8") as f:
        sql_script = f.read()
    cursor.executescript(sql_script)
    conexion.commit()
    print(" datos puestos desde personas_desordenadas.sql")
else:
    print(" los datos ya estaban cargados y no se insertaron de nuevo")

#esta es la funcion de busqueda
def buscar_por_inicial(letra):
    cursor.execute("SELECT * FROM personas WHERE nombre LIKE ?", (letra + '%',))
    return cursor.fetchall()

def buscar_por_fecha(fecha_limite):
    cursor.execute("SELECT * FROM personas WHERE fecha_nacimiento < ?", (fecha_limite,))
    return cursor.fetchall()

#aqui es donde yo puedo poner como quiero que me aparezca 
print("\n personas cuyo nombre empieza con 'J':") #se cambia la letra aqui y abajo
for persona in buscar_por_inicial("J"):
    print(persona)


print("\n personas nacidas antes del 17-03-2006:") #se cambia la fecha aqui y abajo
for persona in buscar_por_fecha("2006-03-17"):
    print(persona)



conexion.close()

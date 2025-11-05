# 1. ME CONECTO A LA BASE DE DATOS
import os, psycopg
url = os.getenv("DATABASE_URL")
connection = psycopg.connect(url)
cur = connection.cursor()
print("BD conectada con éxito")

#2. CREAMOS LA TABLA
# cur.execute("CREATE TABLE ...") estás diciéndole al servidor de PostgreSQL:
# “Oye, crea una tabla con esta estructura.” Y Python le envía esa instrucción SQL directamente al servidor

# Las tres comillas es porque el texto tiene varias lineas

# connection.commit() Guarda los cambios permanentes

cur.execute("""                          
CREATE TABLE IF NOT EXISTS characters (
    id INT PRIMARY KEY,
    name TEXT,
    status TEXT,
    species TEXT,
    type TEXT,
    gender TEXT,
    origin_name TEXT,
    location_name TEXT,
    image TEXT,
    url TEXT,
    created TIMESTAMP
);
""")


#3. LLAMO A LA API
import requests
response = requests.get("https://rickandmortyapi.com/api/character")
print(response)
data = response.json()
print(data)


#4. PREPARO LOS DATOS DE LA API PARA INSERTARLOS EN LA BASE DE DATOS
characters = []
for c in data['results']:
    characters.append((
        c['id'], c['name'], c['status'], c['species'], c['type'],
        c['gender'], c['origin']['name'], c['location']['name'],
        c['image'], c['url'], c['created']
    ))


#5. INSERTAMOS LOS DATOS

# RECORDAMOS QUE LOS %S SON MARCADORES DE POSICION

# ON CONFLICT (id) DO NOTHING → Si intentas insertar un personaje con un id que ya existe, no dupliques; simplemente no hagas nada
query = """
INSERT INTO characters (id, name, status, species, type, gender,
origin_name, location_name, image, url, created)
VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
ON CONFLICT (id) DO NOTHING;
"""

cur.executemany(query, characters)
connection.commit()
print(f"{len(characters)} personajes añadidos")

# cur.executemany(query, characters)
# cur es tu cursor (la “pluma” que escribe en la base de datos).
# executemany() sirve para ejecutar la misma consulta muchas veces, con datos distintos.

# query → es la plantilla del INSERT (con los %s)
# characters → es la lista de tuplas que creamos antes con todos los personajes.



#6. COMPROBAR CON FETCHALL()

cur.execute("SELECT id, name, species FROM characters LIMIT 10;")
print(cur.fetchall())


#7. CERRAMOS CONEXION

connection.commit()
cur.close()
connection.close()
from database import create_app, db
from models import Autor, Libro, Genero

app = create_app()

# ✅ 1. Crear BD
def init_db():
    db.create_all()
    print("Base de datos creada")

# ✅ 2. Insertar datos
def insertar_datos():
    autor1 = Autor(nombre="Gabriel Garcia Marquez", nacionalidad="Colombiano")
    autor2 = Autor(nombre="Mario Vargas Llosa", nacionalidad="Peruano")
    autor3 = Autor(nombre="Julio Verne", nacionalidad="Frances")

    g1 = Genero(nombre="Ficcion")
    g2 = Genero(nombre="Ciencia")
    g3 = Genero(nombre="Historia")
    g4 = Genero(nombre="Tecnologia")

    libro1 = Libro(titulo="Cien años de soledad", anio=1967, autor=autor1)
    libro2 = Libro(titulo="La ciudad y los perros", anio=1963, autor=autor2)
    libro3 = Libro(titulo="Viaje al centro de la tierra", anio=1864, autor=autor3)
    libro4 = Libro(titulo="El amor en los tiempos del cólera", anio=1985, autor=autor1)
    libro5 = Libro(titulo="20 mil leguas de viaje submarino", anio=1870, autor=autor3)

    # Relaciones N-M
    libro1.generos.append(g1)
    libro2.generos.extend([g1, g3])
    libro3.generos.append(g2)
    libro4.generos.append(g1)
    libro5.generos.extend([g2, g4])

    db.session.add_all([
        autor1, autor2, autor3,
        g1, g2, g3, g4,
        libro1, libro2, libro3, libro4, libro5
    ])

    db.session.commit()
    print("Datos insertados")

# ✅ 3. Consultar datos
def consultar_datos():
    autores = Autor.query.all()

    for autor in autores:
        print(f"\nAutor: {autor.nombre}")
        for libro in autor.libros:
            print(f"  Libro: {libro.titulo}")
            for genero in libro.generos:
                print(f"    Genero: {genero.nombre}")

# ✅ 4. Actualizar datos
def actualizar_datos():
    libro = Libro.query.first()
    if libro:
        libro.titulo = "Titulo actualizado"
        db.session.commit()
        print("Libro actualizado")

# ✅ 5. Eliminar datos (CASCADE)
def eliminar_datos():
    autor = Autor.query.first()
    if autor:
        db.session.delete(autor)
        db.session.commit()
        print("Autor eliminado con sus libros")

# ▶️ Ejecutar todo
if __name__ == "__main__":
    with app.app_context():
        init_db()
        insertar_datos()
        consultar_datos()
        actualizar_datos()
        eliminar_datos()
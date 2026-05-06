from database import db

# 🔗 Tabla intermedia N-M
libro_genero = db.Table('libro_genero',
    db.Column('libro_id', db.Integer, db.ForeignKey('libro.id')),
    db.Column('genero_id', db.Integer, db.ForeignKey('genero.id'))
)
# 👤 Autor
class Autor(db.Model):
    __tablename__ = 'autor'

    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(50))
    nacionalidad = db.Column(db.String(50))
    libros = db.relationship('Libro', backref='autor', cascade="all, delete")
# 📚 Libro
class Libro(db.Model):
    __tablename__ = 'libro'
    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(100))
    anio = db.Column(db.Integer)
    autor_id = db.Column(db.Integer, db.ForeignKey('autor.id'))
    generos = db.relationship('Genero', secondary=libro_genero, backref='libros')

# 🏷️ Genero
class Genero(db.Model):
    __tablename__ = 'genero'

    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(50))
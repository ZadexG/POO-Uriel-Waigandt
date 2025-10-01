class Libro:
    def __init__(self, titulo, autor, isbn):
        self.__titulo = titulo
        self.__autor = autor
        self.__isbn = isbn
        self.__estadoDisponible = True

    def prestar(self):
        if self.__estadoDisponible:
            self.__estadoDisponible = False
            return True
        return False

    def devolver(self):
        self.__estadoDisponible = True

    def get_isbn(self):
        return self.__isbn

    def get_estado(self):
        return self.__estadoDisponible

    def get_autor(self):
        return self.__autor

    def get_titulo(self):
        return self.__titulo

    def __str__(self):
        estado = "Disponible" if self.__estadoDisponible else "Prestado"
        return f"Título: {self.__titulo} - Autor: {self.__autor} - ISBN: {self.__isbn} - Estado: {estado}"


class Miembro:
    def __init__(self, nombre, id):
        self.__nombre = nombre
        self.__id = id
        self.__libros_prestados = []

    def get_id(self):
        return self.__id

    def get_nombre(self):
        return self.__nombre

    def pedir_prestado(self, libro):
        if libro.prestar():
            self.__libros_prestados.append(libro)

    def devolver_libro(self, libro):
        if libro in self.__libros_prestados:
            self.__libros_prestados.remove(libro)
            libro.devolver()

    def __str__(self):
        libros_prestados = ", ".join([libro.get_titulo() for libro in self.__libros_prestados])
        return f"Nombre: {self.__nombre} - ID: {self.__id} - Libros prestados: {libros_prestados if libros_prestados else 'Ninguno'}"


class Biblioteca:
    def __init__(self):
        self.miembros = []
        self.libros = []

    def agregarLibro(self, libro):
        self.libros.append(libro)

    def eliminarLibro(self, libro):
        if libro in self.libros:
            self.libros.remove(libro)

    def agregarMiembro(self, miembro):
        self.miembros.append(miembro)

    def eliminarMiembro(self, miembro):
        if miembro in self.miembros:
            self.miembros.remove(miembro)

    def consultarLibros(self):
        for libro in self.libros:
            print(libro)

    def consultarMiembros(self):
        for miembro in self.miembros:
            print(miembro)


# Ejemplo de uso
biblioteca = Biblioteca()

libro1 = Libro("Don Quijote", "Cervantes", 234566)
libro2 = Libro("Martín Fierro", "José Hernández", 987654)
miembro1 = Miembro("Leandro", "23")

biblioteca.agregarLibro(libro1)
biblioteca.agregarLibro(libro2)
biblioteca.agregarMiembro(miembro1)

miembro1.pedir_prestado(libro1)

# Consultar libros y miembros
biblioteca.consultarLibros()
biblioteca.consultarMiembros()


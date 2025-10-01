class Curso:
    def __init__(self, nombre, codigo, profesor, capacidad):
        self.__nombre = nombre
        self.__codigo = codigo
        self.__profesor = profesor
        self.__capacidad = capacidad
        self.__estudiantesInscriptos = []

    def getCodigo(self):
        return self.__codigo

    def agregarEstudiante(self, estudiante):
        if self.cuposDisponibles() and estudiante not in self.__estudiantesInscriptos:
            self.__estudiantesInscriptos.append(estudiante)
            return True
        else:
            return False

    def cuposDisponibles(self):
        return self.__capacidad > len(self.__estudiantesInscriptos)

    def bajaEstudiante(self, estudiante):
        if estudiante in self.__estudiantesInscriptos:
            self.__estudiantesInscriptos.remove(estudiante)

    def __str__(self):
        return f"Codigo: {self.__codigo} - Nombre {self.__nombre} - Profesor: {self.__profesor} - NroEstudInsc {len(self.__estudiantesInscriptos)} - Cupos Disponibles {self.__capacidad - len(self.__estudiantesInscriptos)}"

    def listadoEstudiantes(self):
        return "\n".join([estudiante.__str__() for estudiante in self.__estudiantesInscriptos])


class Estudiante:
    def __init__(self, nombre, apellido, matricula, carrera):
        self.__nombre = nombre
        self.__apellido = apellido
        self.__matricula = matricula
        self.__carrera = carrera
        self.__cursos = []

    def getMatricula(self):
        return self.__matricula

    def inscribeCurso(self, curso):
        self.__cursos.append(curso)

    def bajaCurso(self, curso):
        if curso in self.__cursos:
            self.__cursos.remove(curso)

    def __str__(self):
        retorno = f"{self.__matricula} - Nombre {self.__apellido}, {self.__nombre} - Carrera {self.__carrera} \n"
        retorno += "\n".join([curso.__str__() for curso in self.__cursos])
        return retorno


class Facultad:
    def __init__(self):
        self.__estudiantes = []
        self.__cursos = []

    def altaEstudiante(self, nombre, apellido, matricula, carrera):
        estudiante = Estudiante(nombre, apellido, matricula, carrera)
        if estudiante not in self.__estudiantes:
            self.__estudiantes.append(estudiante)

    def altaCurso(self, nombre, codigo, profesor, capacidad):
        capacidad = int(capacidad)  # Convertir capacidad a entero
        curso = Curso(nombre, codigo, profesor, capacidad)
        if curso not in self.__cursos:
            self.__cursos.append(curso)

    def bajaEstudiante(self, matricula):
        hayEstudiantes, estudiante = self.getEstudiante(matricula)
        if hayEstudiantes:
            self.__estudiantes.remove(estudiante)

    def bajaCurso(self, codigo):
        curso = self.getCurso(codigo)
        if curso:
            self.__cursos.remove(curso)

    def getEstudiante(self, matricula):
        for estudiante in self.__estudiantes:
            if estudiante.getMatricula() == matricula:
                return True, estudiante
        return False, None

    def getCurso(self, codigo):
        for curso in self.__cursos:
            if curso.getCodigo() == codigo:
                return curso
        return None

    def inscribeEstudianteCurso(self, matricula, codigo):
        hayEstudiante, estudiante = self.getEstudiante(matricula)
        curso = self.getCurso(codigo)
        
        if hayEstudiante and curso:
            if curso.agregarEstudiante(estudiante):
                estudiante.inscribeCurso(curso)

    def listadoEstudiantes(self):
        for estudiante in self.__estudiantes:
            print(estudiante)

    def listadoCursos(self):
        for curso in self.__cursos:
            print(curso)


# #############################

facultad = Facultad()
opcion = 0

while opcion != 10:
    print("1. Crear un alumno.")
    print("2. Dar de baja alumno del sistema.")
    print("3. Inscribir un alumno a un curso.")
    print("4. Dar de baja un alumno de un curso.")
    print("5. Consultar alumnos. -Lista Estudiante- Curso Inscriptos")
    print("6. Consultar alumnos dentro de un curso.")
    print("7. Agregar un curso nuevo.")
    print("8. Eliminar un curso.")
    print("9. Consultar cursos.")
    print("10. Salir del sistema.")
    
    opcion = int(input("Ingrese la opcion que desea ejecutar: "))

    if opcion == 1:
        nombre = input("Ingrese su nombre: ")
        apellido = input("Ingrese su apellido: ")
        matricula = input("Ingrese su matricula: ")
        carrera = input("Ingrese su carrera: ")
        facultad.altaEstudiante(nombre, apellido, matricula, carrera)

    elif opcion == 2:
        matricula = input("Ingrese su matricula: ")
        facultad.bajaEstudiante(matricula)

    elif opcion == 3:
        matricula = input("Ingrese su matricula: ")
        codigo = input("Ingrese codigo de curso: ")
        facultad.inscribeEstudianteCurso(matricula, codigo)

    elif opcion == 4:
        codigo = input("Ingrese codigo curso: ")
        matricula = input("Ingrese su matricula: ")
        curso = facultad.getCurso(codigo)
        estudiante = facultad.getEstudiante(matricula)[1]  # Obtener estudiante
        if estudiante and curso:
            estudiante.bajaCurso(curso)
            curso.bajaEstudiante(estudiante)

    elif opcion == 5:
        facultad.listadoEstudiantes()

    elif opcion == 6:
        codigo = input("Ingrese codigo curso: ")
        curso = facultad.getCurso(codigo)
        if curso:
            print(curso)
            curso.listadoEstudiantes()

    elif opcion == 7:
        nombre = input("Ingrese nombre de curso: ")
        codigo = input("Ingrese codigo: ")
        profesor = input("Ingrese profesor: ")
        capacidad = input("Ingrese la capacidad: ")
        facultad.altaCurso(nombre, codigo, profesor, capacidad)

    elif opcion == 8:
        codigo = input("Ingrese codigo: ")
        facultad.bajaCurso(codigo)

    elif opcion == 9:
        facultad.listadoCursos()
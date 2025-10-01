from datetime import datetime

class Persona:
    def __init__(self, dni, nombre, direccion, telefono):
        self.__dni = dni
        self.__nombre = nombre
        self.__direccion = direccion        
        self.__telefono = telefono
    
    def __str__(self):
        return f"{self.__nombre} - {self.__telefono}"
    
    def getDni(self):
        return self.__dni
    
    def getNombre(self):
        return self.__nombre
        
    def setDireccion(self, direccion):
        self.__direccion = direccion
    
    def setTelefono(self, telefono):
        self.__telefono = telefono
    

class Cliente(Persona):
    def __init__(self, dni, nombre, direccion, telefono):
        super().__init__(dni, nombre, direccion, telefono)
        self.__mascotas = []
        
    def agregar_mascota(self, mascota):
        self.__mascotas.append(mascota)
    
    def getMascotas(self):
        return self.__mascotas


class Veterinario(Persona):
    def __init__(self, dni, nombre, direccion, telefono, matricula, especialidad, disponibilidad):
        super().__init__(dni, nombre, direccion, telefono)
        self.__matricula = matricula
        self.__especialidad = especialidad
        self.__disponibilidad = disponibilidad
    
    def __str__(self):
        return f"Veterinario: {self.getNombre()} - Matrícula: {self.__matricula}"
    
    def getEspecialidad(self):
        return self.__especialidad


class Mascota:
    __contador_id = 1
    def __init__(self, nombre, especie, raza, edad):
        self.__id = Mascota.__contador_id
        Mascota.__contador_id += 1
        self.__nombre = nombre
        self.__especie = especie
        self.__raza = raza
        self.__edad = edad
        self.__historia_clinica = []
    
    def getNombre(self):
        return self.__nombre 
        
    def getId(self):
        return self.__id 
    
    def agregar_historia(self, consulta):
        self.__historia_clinica.append(consulta)

    def getHistoriaClinica(self):
        return "\n".join(self.__historia_clinica)


class Producto:
    def __init__(self, nombre, precio, cantStock=0):
        self.__nombre = nombre
        self.__precio = precio
        self.__cantStock = cantStock

    def __str__(self):
        return f"{self.__nombre} - ${self.__precio} - Stock: {self.__cantStock}"


class Turno:
    def __init__(self, cliente, mascota, veterinario, fecha):
        self.__cliente = cliente
        self.__mascota = mascota
        self.__veterinario = veterinario
        self.__fecha = fecha

    def __str__(self):
        return f"Turno: {self.__fecha} - {self.__mascota.getNombre()} con {self.__veterinario.getNombre()}"


class Venta:
    def __init__(self, cliente, producto, cantidad):
        self.__cliente = cliente
        self.__producto = producto
        self.__cantidad = cantidad
        self.__fecha = datetime.now()
    
    def __str__(self):
        return f"Venta: {self.__cantidad} x {self.__producto} a {self.__cliente.getNombre()} ({self.__fecha})"


class Clinica:
    def __init__(self):
        self.__clientes = []
        self.__veterinarios = []
        self.__mascotas = []
        self.__productos = []
        self.__turnos = []
        self.__ventas = []
    
    # Clientes
    def agregar_cliente(self, cliente):
        self.__clientes.append(cliente)
        
    def bajaCliente(self, dni):
        cliente = self.buscaCliente(dni)
        if cliente:
            self.__clientes.remove(cliente)
        
    def modificarCliente(self, dni, direccion, telefono):
        cliente = self.buscaCliente(dni)
        if cliente:
            cliente.setDireccion(direccion)
            cliente.setTelefono(telefono)
    
    def buscaCliente(self, dni):
        for cliente in self.__clientes:
            if cliente.getDni() == dni:
                return cliente
        return None
    
    # Veterinarios
    def agregar_veterinario(self, veterinario):
        self.__veterinarios.append(veterinario)
    
    def buscaVeterinario(self, dni):
        for veterinario in self.__veterinarios:
            if veterinario.getDni() == dni:
                return veterinario
        return None
    
    # Mascotas
    def agregar_mascota(self, mascota):
        self.__mascotas.append(mascota)
    
    def buscaMascota(self, id):
        for mascota in self.__mascotas:
            if mascota.getId() == id:
                return mascota
        return None
    
    # Turnos
    def agendarTurno(self, turno):
        self.__turnos.append(turno)
    
    def listarTurnos(self):
        if not self.__turnos:
            print("No hay turnos registrados.")
        for t in self.__turnos:
            print(t)


# ================== MENU ==================
clinica = Clinica()
opcion = -1

while opcion != 0:
    print("\n--- MENU VETERINARIA ---")
    print("1. Registrar Cliente")
    print("2. Modificar Cliente")
    print("3. Eliminar Cliente")
    print("4. Registrar Veterinario")
    print("10. Agendar Turno")
    print("16. Listar Turnos")
    print("0. Salir")
    
    opcion = int(input("Ingrese una opción: "))

    if opcion == 1:
        dni = input("DNI: ")
        nombre = input("Nombre: ")
        direccion = input("Dirección: ")
        telefono = input("Teléfono: ")
        cliente = Cliente(dni, nombre, direccion, telefono)
        clinica.agregar_cliente(cliente)
        print("Cliente registrado con éxito.")
    
    elif opcion == 2:
        dni = input("DNI del cliente: ")
        direccion = input("Nueva dirección: ")
        telefono = input("Nuevo teléfono: ")
        clinica.modificarCliente(dni, direccion, telefono)
        print("Cliente modificado con éxito.")
    
    elif opcion == 3:
        dni = input("DNI del cliente a eliminar: ")
        clinica.bajaCliente(dni)
        print("Cliente eliminado.")
    
    elif opcion == 4:
        dni = input("DNI: ")
        nombre = input("Nombre: ")
        direccion = input("Dirección: ")
        telefono = input("Teléfono: ")
        matricula = input("Matrícula: ")
        especialidad = input("Especialidad: ")
        disponibilidad = input("Disponibilidad: ")
        vet = Veterinario(dni, nombre, direccion, telefono, matricula, especialidad, disponibilidad)
        clinica.agregar_veterinario(vet)
        print("Veterinario registrado.")
    
    elif opcion == 10:
        dni = input("DNI del cliente: ")
        cliente = clinica.buscaCliente(dni)
        if not cliente:
            print("Cliente no encontrado.")
            continue

        nombreMascota = input("Nombre mascota: ")
        especie = input("Especie: ")
        raza = input("Raza: ")
        edad = input("Edad: ")
        mascota = Mascota(nombreMascota, especie, raza, edad)
        cliente.agregar_mascota(mascota)
        clinica.agregar_mascota(mascota)

        dniVet = input("DNI del veterinario: ")
        veterinario = clinica.buscaVeterinario(dniVet)
        if not veterinario:
            print("Veterinario no encontrado.")
            continue

        fecha_str = input("Ingrese fecha (YYYY-MM-DD HH:MM): ")
        try:
            fecha = datetime.strptime(fecha_str, "%Y-%m-%d %H:%M")
        except ValueError:
            print("Formato de fecha incorrecto.")
            continue

        turno = Turno(cliente, mascota, veterinario, fecha)
        clinica.agendarTurno(turno)
        print("Turno agendado con éxito.")
    
    elif opcion == 16:
        clinica.listarTurnos()
    
    elif opcion == 0:
        print("Saliendo...")

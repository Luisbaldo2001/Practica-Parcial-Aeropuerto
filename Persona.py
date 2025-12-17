class Persona:
    def __init__(self, id, nombre, cedula, telefono):
        self.id = id
        self.nombre = nombre
        self.cedula = cedula 
        self.telefono = telefono 



    def show(self):
        print(f"Id: {self.id}")
        print(f"Nombre: {self.nombre}")
        print(f"Cedula: {self.cedula}")
        print(f"Telefono: {self.telefono}")


class Piloto(Persona):
    def __init__(self, id, nombre, cedula, telefono, anos_experiencia, tipo_avion):
        super().__init__(id, nombre, cedula, telefono)
        self.anos_experiencia = anos_experiencia
        self.tipo_avion = tipo_avion

    def show(self):
        super().show()
        print(f"Anos experiencia: {self.anos_experiencia}")
        print(f"Tipo de avion: {self.tipo_avion}")

class Pasajero(Persona):
    def __init__(self, id, nombre, cedula, telefono, millas_vuelo, confirmado):
        super().__init__(id, nombre, cedula, telefono)
        self.millas_vuelo = millas_vuelo
        self.confirmado = confirmado

    def show(self):
        super().show()
        print(f"Millas recorridas: {self.millas_vuelo}")
        print(f"Asistencia confirmada: {self.confirmado}")


    
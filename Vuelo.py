class Vuelo:
    def __init__(self, id, fecha_salida, lugar_despegue, destino, id_piloto, ids_pasajeros):
        self.id = id 
        self.fecha_salida = fecha_salida
        self.lugar_despegue = lugar_despegue
        self.destino = destino
        self.id_piloto = id_piloto
        self.ids_pasajeros = ids_pasajeros

    def show(self):
        print(f"Id: {self.id}")
        print(f"Fecha de salida: {self.fecha_salida}")
        print(f"Lugar de despegue: {self.lugar_despegue}")
        print(f"Destino: {self.destino}")
        print(f"piloto: {self.id_piloto.nombre}")
        print(f"Pasajeros:")

        for pasajero in self.ids_pasajeros:
            print(f"\t{pasajero.nombre} - {pasajero.cedula} ({pasajero.confirmado})")
        

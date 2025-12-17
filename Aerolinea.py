from Persona import Piloto, Pasajero
from Vuelo import Vuelo

class Aerolinea:
    def __init__(self, db):
        self.db = db

    def start(self):
        self.iniciar_objetos()

        while True:
            print()
            menu = input("Seleccione una opcion:\n1-Lista de pilotos\n2-Lista de pasajeros\n3-Lista de vuelos\n4-Confirmar documentos\n5-Volver menu\n6-Finalizar programa\n7-Cancelar Vuelo\n")

            if menu == "1":
                for piloto in self.pilotos:
                    print()
                    piloto.show()

            elif menu == "2":
                for pasajero in self.pasajeros:
                    print()
                    pasajero.show()

            elif menu == "3":
                for vuelo in self.vuelos:
                    print()
                    vuelo.show()

            elif menu == "4":
                cedula = input("Introduzca cedula de pasajero a confirmar:")
                pasajero_encontrado = None
                for pasajeros_abordo in self.vuelos:
                    for pasajero in pasajeros_abordo.ids_pasajeros:
                        if cedula == pasajero.cedula:
                            pasajero.confirmado = True
                            pasajero_encontrado = True

                if pasajero_encontrado:
                    print("Pasajero confirmado exitosamente")
                else:
                    print("pasajero no encontrado")

            elif menu == "5":
                pass

            elif menu == "6":
                break

            elif menu == "7":
                for vuelo in self.vuelos:
                    print()
                    vuelo.show()
            
                print()
                id_vuelo = input("Inserte el id del vuelo que desee eliminar:")
                if id_vuelo.isnumeric():
                    id_vuelo = int(id_vuelo)
                else:
                    print("Numero invalido")
                    continue


                for vuelo in self.vuelo:
                    if id_vuelo == vuelo.id:
                        self.vuelo.remove(vuelo)


        
    def iniciar_objetos(self):
        pilotos_dic = self.db["pilotos"]
        pasajeros_dic = self.db["pasajeros"]
        vuelos_dic = self.db["vuelos"]

        self.pilotos=[]
        self.pasajeros=[]
        self.vuelos=[]

        for piloto in pilotos_dic:
            self.pilotos.append(Piloto(piloto["id"], piloto["nombre"], piloto["cedula"],piloto["telefono"], piloto["años_experiencia"], piloto["tipo_avion"]))

        for pasajeros in pasajeros_dic:
            self.pasajeros.append(Pasajero(pasajeros["id"], pasajeros["nombre"], pasajeros["cedula"],pasajeros["telefono"], pasajeros["millas_vuelo"], pasajeros["confirmado"]))

        for vuelo in vuelos_dic:

            piloto_encontrado = None
            for piloto in self.pilotos:
                if piloto.id == vuelo["id_piloto"]:
                    piloto_encontrado = piloto

            pasajeros_encontrados = []
            for pasajero in self.pasajeros:
                for vuelo_pasajeros_id in vuelo["ids_pasajeros"]:
                    if pasajero.id == vuelo_pasajeros_id:
                        pasajeros_encontrados.append(pasajero)
            

            self.vuelos.append(Vuelo(vuelo["id"], vuelo["fecha_salida"], vuelo["lugar_despegue"], vuelo["destino"], piloto_encontrado, pasajeros_encontrados))





    






        

       
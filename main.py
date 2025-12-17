from Aerolinea import Aerolinea
from db import db

def main():
    aerolinea = Aerolinea(db)
    aerolinea.start()

main()


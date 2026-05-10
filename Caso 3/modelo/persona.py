# modelo/persona.py

class Persona:

    _contador = 0 

    def __init__(self, nombre):
        Persona._contador += 1
        self._turno = Persona._contador 
        self._nombre = nombre 



    @property
    def nombre(self):
        return self._nombre
    @property 
    def turno(self):
        return self._turno

    def __str__(self):
        return f"Turno #{self.turno} - {self.nombre} "
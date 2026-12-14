from dataclasses import dataclass
@dataclass

class Magazzino:
    id :int
    nome:str
    citta:str
    superfice: float
    capienza: float
    attvo:int

    def __str__(self):
         return f'{self.id} | { self.nome } | { self.citta } | {self.superfice} | {self.capienza} | {self.attvo}'

    def __hash__(self):
         return hash(self.id)
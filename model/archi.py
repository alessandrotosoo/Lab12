from dataclasses import dataclass
@dataclass()
class Arco:
    id_magazzino_1: int
    id_magazzino_2: int
    peso: float
    def __str__(self):
        return {self.id_magazzino_1} | {self.id_magazzino_2} | {self.peso}

    def __hash__(self):
        return hash((self.id_magazzino_1, self.id_magazzino_2))



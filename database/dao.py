from database.DB_connect import DBConnect
from model.magazzino import Magazzino

class DAO:
    """
    Implementare tutte le funzioni necessarie a interrogare il database.
    """
    # TODO
    @staticmethod
    def get_cammino():
        cnx = DBConnect.get_connection()
        cursor = cnx.cursor()
        query = '''select r.id_magazzino1, r.id_magazzino2, r.distanza, r.tipo_strada, r.anno
                    from rotta r'''

        cursor.execute(query)
        lista_cammino = []
        for row in cursor:
            fattore_strada = 0
            if row[3] == 'autostrada':
                fattore_strada = float(row[2])
            elif row[3] == 'statale':
                fattore_strada = float(row[2]) * 1.5
            elif row[3] == 'sterrata':
                fattore_strada = float(row[2]) * 2

            lista_cammino.append([row[0], row[1], fattore_strada, row[4]])

        cursor.close()
        cnx.close()
        return lista_cammino

    @staticmethod
    def get_magazzini():
        cnx = DBConnect.get_connection()
        cursor = cnx.cursor()
        query = '''select *
                    from magazzino'''

        cursor.execute(query)
        lista_magazzini = []
        for row in cursor:
            lista_magazzini.append(Magazzino(*row))

        cursor.close()
        cnx.close()

        return lista_magazzini






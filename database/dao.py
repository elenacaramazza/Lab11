from database.DB_connect import DBConnect
from model.stazione import Stazione
from model.tratta import Tratta

class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """
    # TODO
    @staticmethod
    def get_all_stazioni()->list[Stazione]:

        conn = DBConnect.get_connection()
        if conn is None:
            print("Errore di connessione al database")
            return

        cursor = conn.cursor(dictionary=True)
        query="SELECT * FROM stazione"
        result=[]

        try:
            cursor.execute(query)
            for row in cursor:
                s=Stazione(**row)
                result.append(s)
        except Exception as e:
            print(f"Errore durante l'esecuzione della query:{e}")
        finally:
            cursor.close()
            conn.close()

        return result

    @staticmethod
    def get_all_tratte() -> list[Tratta]:

        conn = DBConnect.get_connection()
        if conn is None:
            print("Errore di connessione al database")
            return

        cursor = conn.cursor(dictionary=True)
        query = "SELECT * FROM tratta"
        result = []

        try:
            cursor.execute(query)
            for row in cursor:
                t = Tratta(**row)
                result.append(t)
        except Exception as e:
            print(f"Errore durante l'esecuzione della query:{e}")
        finally:
            cursor.close()
            conn.close()

        return result



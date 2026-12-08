from database.dao import DAO

lista_stazioni=DAO.get_all_stazioni()
for stazione in lista_stazioni:
    print(stazione)

lista_tratte=DAO.get_all_tratte()
for tratta in lista_tratte:
    print(tratta)
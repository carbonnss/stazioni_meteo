from operator import itemgetter


def leggi_file(nome_file):
    with open(nome_file, 'r', encoding='utf-8') as f:
        citta = nome_file.split('.')[0]
        print(f"Report metereologico per la stazione di {citta}")
        intestazione = f.readline().rstrip().split(';')
        # print(intestazione)
        spazio = ""
        print(f"{spazio:>23}", end="  ")
        for i in range(1, len(intestazione)):
            print(f"{intestazione[i]:<25}", end="")
        print()
        lista_misurazioni_giornaliere = []
        giorno = ""
        for line in f:
            campi = line.rstrip().split(';')
            # print(campi)
            giornoLetto = campi[0].split(' ')[0]  # lo [0] sarebbe la stessa cosa che scrivere giorno = data[0]
            # print(data)

            if giornoLetto != giorno:
                # ci troviamo nel nuovo giorno

                if giorno != "":
                    # print(lista_misurazioni_giornaliere) # lista misurazioni del giorno precedente
                    # calcoli della giornata precedente
                    print(f"{giorno}")
                    # media, massimo, minimo e la moda su lista di dizionari
                    media(lista_misurazioni_giornaliere)
                    massimo(lista_misurazioni_giornaliere)
                    minimo(lista_misurazioni_giornaliere)
                    moda(lista_misurazioni_giornaliere)
                    # massimo
                    # resetta lista_misurazioni
                    lista_misurazioni_giornaliere = []
                giorno = giornoLetto

            misurazione = {}
            # misurazione[ intestazione[n] ] = campi[n]
            for i in range(1, len(intestazione)):
                misurazione[intestazione[i]] = float(campi[i])
            # print(misurazione)
            lista_misurazioni_giornaliere.append(misurazione)

        print(f"{giorno}")
        media(lista_misurazioni_giornaliere)
        massimo(lista_misurazioni_giornaliere)
        minimo(lista_misurazioni_giornaliere)
        moda(lista_misurazioni_giornaliere)


def media(lista_misurazioni_giornaliere):
    titolo = 'Media'
    print(f"{titolo:<25}", end='')
    # ciclo sulle chiavi del dizionario
    for key in lista_misurazioni_giornaliere[0].keys():  # .keys restituisce la lista di chiavi di un dizionari,
        # ma noi abbiamo una lista di dizionari che hanno tutti le stesse chiavi,
        # quindi posso lavorare solo sul primo elemento.
        # key = 'Temp', key = 'Rugiada', ...
        cont = 0
        somma = 0

        for misurazione in lista_misurazioni_giornaliere:
            somma += misurazione[key]
            cont += 1

        media = somma / cont
        print(f"{media:<25.2f}", end=' ')

    print()


def massimo(lista_misurazioni_giornaliere):
    titolo = 'Massimo'
    print(f"{titolo:<25}", end='')
    for chiave in lista_misurazioni_giornaliere[0].keys():
        massimo = max(lista_misurazioni_giornaliere, key=itemgetter(chiave))
        print(f"{massimo[chiave]:<25.2f}", end=" ")

    print()


def minimo(lista_misurazioni_giornaliere):
    titolo = 'Minimo'
    print(f"{titolo:<25}", end='')
    for chiave in lista_misurazioni_giornaliere[0].keys():
        minimo = min(lista_misurazioni_giornaliere, key=itemgetter(chiave))
        print(f"{minimo[chiave]:<25.2f}", end=" ")

    print()


def moda(lista_misurazioni_giornaliere):
    titolo = 'Moda'
    print(f"{titolo:<25}", end='')
    # elemento che compare più volte
    for chiave in lista_misurazioni_giornaliere[0].keys():
        diz_occorrenze = {}
        for misurazione in lista_misurazioni_giornaliere:
            if misurazione[chiave] in diz_occorrenze:
                diz_occorrenze[misurazione[chiave]] = diz_occorrenze[misurazione[chiave]] + 1
            else:
                diz_occorrenze[misurazione[chiave]] = 1

        # cerca il massimo tra i valori del dizionario
        first = True
        for elementi in diz_occorrenze.items():
            # .items() restituisce una tupla composta da (chiave, valore)
            if first:
                chiave_max = elementi[0]
                valore_max = elementi[1]
                first = False
            if valore_max < elementi[1]:
                valore_max = elementi[1]
                chiave_max = elementi[0]

        print(f"{chiave_max:<25.2f}", end=" ")

    print()


def main():
    nome_file = input("nome file:")
    try:
        leggi_file(nome_file)
    except FileNotFoundError:
        print('File non trovato\n')
        nome_file = input("nome file:")
        leggi_file(nome_file)


main()

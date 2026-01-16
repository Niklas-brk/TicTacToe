import pprint
import os
def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")

def check_gewinner(spielfeld):
    #wagerecht
    for zeile in range(1, 4):
        if spielfeld[zeile][1] == spielfeld[zeile][2] == spielfeld[zeile][3] != "":
            return spielfeld[zeile][1]
    
    #senkrecht
    for spalte in range(1, 4):
        if spielfeld[1][spalte] == spielfeld[2][spalte] == spielfeld[3][spalte] != "":
            return spielfeld[1][spalte]
        
    #diagonal
    if spielfeld[1][1] == spielfeld[2][2] == spielfeld[3][3] != "":
        return spielfeld[1][1]

    if spielfeld[1][3] == spielfeld[2][2] == spielfeld[3][1] != "":
        return spielfeld[1][3]
    
    return None

def check_unentschieden(spielfeld):
    for zeile in range(1, 4):
        for spalte in range(1, 4):
            if spielfeld[zeile][spalte] == "":
                return False
    return True

def nochmal_spielen():
    while True:
        antwort = input("Nochmal spielen? (j/n): ").lower()
        if antwort == "j":
            return True
        elif antwort == "n":
            return False
        else:
            print("Bitte nur j oder n eingeben.")


gewinner = None
spieler = []
spieler_x = input("Bitte geben Sie den Namen von Spieler X ein: ")
spieler_o = input("Bitte geben Sie den namen von Spieler O ein: ")
spieler.append(spieler_x)
spieler.append(spieler_o)

spielfeld = [["","1","2","3"], 
             ["1","","",""],
             ["2","","",""],
             ["3","","",""]]

for zeile in spielfeld:
    print("|".join(cell if cell != "" else " " for cell in zeile))

#Eingabe von Spieler X
while True:
    try:
        while True:
            try:
                print(f"{spieler_x} ist dran")
                eingabe_spalte = int(input("in welcher Spalte möchtest du deinen Punkt setzen?: "))
                if eingabe_spalte < 1 or eingabe_spalte > 3:
                    print("Bitte gebt nur Zahlen von 1-3 ein!")
                    continue
                eingabe_zeile = int(input("in welcher Zeile möchtest du dein Punkt setzen?: "))
                if eingabe_zeile < 1 or eingabe_zeile >  3:
                    print("Bitte gebt nur Zahlen von 1-3 ein!")
                    continue

                if spielfeld[eingabe_zeile][eingabe_spalte] != "":
                    print("Dieses Feld ist bereits belegt!")
                    continue

                spielfeld[eingabe_zeile][eingabe_spalte] = "X"

                gewinner = check_gewinner(spielfeld)

                if gewinner == "X":
                    clear_screen()
                    for zeile in spielfeld:
                        print("|".join(cell if cell != "" else " " for cell in zeile))
                    print(f"{spieler_x} hat gewonnen!")
                    raise SystemExit

                elif gewinner == "O":
                    clear_screen()
                    for zeile in spielfeld:
                        print("|".join(cell if cell != "" else " " for cell in zeile))
                    print(f"{spieler_o} hat gewonnen!")
                    raise SystemExit
                
                elif check_unentschieden(spielfeld):
                    clear_screen()
                    for zeile in spielfeld:
                        print("|".join(cell if cell != "" else " " for cell in zeile))
                    print("Unentschieden!")
                    raise SystemExit
                
                clear_screen()
                for zeile in spielfeld:
                    print("|".join(cell if cell != "" else " " for cell in zeile))
                break

            except ValueError:
                print("Bitte geb nur Zahlen von 1-3 ein")
        

        #Eingabe von Spieler O
        while True:
            try:
                print(f"{spieler_o} ist dran")
                eingabe_spalte = int(input("in welcher Spalte möchtest du deinen Punkt setzen?: "))
                if eingabe_spalte < 1 or eingabe_spalte > 3:
                    print("Bitte gebt nur Zahlen von 1-3 ein!")
                    continue
                eingabe_zeile = int(input("in welcher Zeile möchtest du dein Punkt setzen?: "))
                if eingabe_zeile < 1 or eingabe_zeile >  3:
                    print("Bitte gebt nur Zahlen von 1-3 ein!")
                    continue

                if spielfeld[eingabe_zeile][eingabe_spalte] != "":
                    print("Dieses Feld ist bereits belegt!")
                    continue

                spielfeld[eingabe_zeile][eingabe_spalte] = "O"

                gewinner = check_gewinner(spielfeld)

                if gewinner == "X":
                    clear_screen()
                    for zeile in spielfeld:
                        print("|".join(cell if cell != "" else " " for cell in zeile))
                    print(f"{spieler_x} hat gewonnen!")
                    raise SystemExit

                elif gewinner == "O":
                    clear_screen()
                    for zeile in spielfeld:
                        print("|".join(cell if cell != "" else " " for cell in zeile))
                    print(f"{spieler_o} hat gewonnen!")
                    raise SystemExit
                
                elif check_unentschieden(spielfeld):
                    clear_screen()
                    for zeile in spielfeld:
                        print("|".join(cell if cell != "" else " " for cell in zeile))
                    print("Unentschieden!")
                    raise SystemExit            
                
                

                clear_screen()
                for zeile in spielfeld:
                    print("|".join(cell if cell != "" else " " for cell in zeile))
                break


            except ValueError:
                print("Bitte geb nur Zahlen von 1-3 ein")
    
    except SystemExit:
        antwort = input("Nochmal spielen? (j/n): ").lower()
        if antwort == "j":
            clear_screen()
            spielfeld = [["","1","2","3"],
                        ["1","","",""],
                        ["2","","",""],
                        ["3","","",""]]
            
            spieler_x = input("Bitte geben Sie den Namen von Spieler X ein: ")
            spieler_o = input("Bitte geben Sie den namen von Spieler O ein: ")
            spieler = [spieler_x, spieler_o]

            for zeile in spielfeld:
                print("|".join(cell if cell != "" else " " for cell in zeile))

            continue   
        
        else:
            print("Tschüss Tschau")
            break     
    






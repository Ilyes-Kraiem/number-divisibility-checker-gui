from PyQt5.uic import loadUi
from PyQt5.QtWidgets import *
from pickle import dump,load

#Ajouter : Allows you to add a number to the text file "Nombres.txt"
def Ajouter():
    nbr=fen.nbr.text()
    if nbr.isdecimal()==False or len(nbr)<15:
        QMessageBox.critical(fen,"erreur","le chaine doit etre de 15 chiffres au plus")
    else:
        f=open("Nombre.txt","a")
        f.write(nbr + "\n")
        f.close()



#AfficherListe(adr) : Displays a text file whose physical name is adr
def AfficherListe(adr):
    fen.lw.clear()
    f=open(adr,"r")
    ch=f.readline()
    while len(ch)!=0:
        ch=ch[:len(ch)-1]
        fen.lw.addItem(ch)
        ch=f.readline()
    f.close()

def Lister():
    AfficherListe("Nombre.txt")
app = QApplication([])
fen = loadUi ("Interface_ Div.ui")
fen.show()
fen.Ajouter.clicked.connect (Ajouter )
fen.Lister.clicked.connect (Lister)
app.exec_()
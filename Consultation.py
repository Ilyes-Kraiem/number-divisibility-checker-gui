from PyQt5.uic import loadUi
from PyQt5.QtWidgets import QApplication, QTableWidgetItem, QMessageBox
from pickle import dump,load
e=dict(Nbr=str(),NbrGenere=str(),Div7=bool(),Div13=bool())
#Div_13 : Function that checks whether a number is divisible by 13 or not
def Div_13(ch):
    x=0
    sig=-1
    while len(ch)>3:
        x=x+int(ch[len(ch)-3:])*sig
        ch=ch[:len(ch)-3]
        sig=sig*-1
    if len(ch)!=0:
        x=x+(int(ch)*sig)
    return abs(x)%13==0
#Div_7 : Function that checks whether a number is divisible by 7 or not
def Div_7(ch):
    chx="132"
    x=0
    i=0
    sig=1
    for j in range(len(ch)-1,-1,-1):
        x=int(ch[j])*(int(chx[i])*sig)+x
        i=i+1
        if i==3:
            i=0
            sig=sig*-1
    if x>9:
       return Div_7(str(x))
    else:
        return x==0 or x==7
def Genere(Nb):
    mot=""
    while Nb!=0:
        R=Nb%3
        match R:
            case 0: y="MA"
            case 1: y="Des"
            case 2:y="Son"
        mot=y+mot
        Nb=Nb // 3
    return mot
def former(adr1,adr2,adr3,adr4):
    f1=open(adr1,"r")
    f2=open(adr2,"wb")
    f3=open(adr3,"w")
    f4=open(adr4,"w")
    ch=f1.readline()
    while len(ch)!=0:
        ch=ch[:len(ch)-1]
        e["Nbr"]=ch
        e["NbrGenere"]=Genere(int(ch))
        test1=Div_7(ch)
        e["Div7"]=test1
        if test1:
            f3.write(ch+"\n")
        test2=Div_13(ch)
        e["Div13"]=test2
        if test2:
            f4.write(ch+"\n")
        dump(e,f2)
        ch=f1.readline()  
    f1.close()
    f2.close()
    f3.close()
    f4.close()
def Afficher():
    former("Nombre.txt","NatureNbr.dat","Div7.txt","Div13.txt")
    f=open("NatureNbr.dat","rb")
    fen.tw.setRowCount(0)
    test=True
    i=0
    while test:
        try:
            e=load(f)
            fen.tw.insertRow(i)
            fen.tw.setItem(i,0,QTableWidgetItem(e["Nbr"]))
            fen.tw.setItem(i,1,QTableWidgetItem(e["NbrGenere"]))
            fen.tw.setItem(i,2,QTableWidgetItem(str(e["Div7"])))
            fen.tw.setItem(i,3,QTableWidgetItem(str(e["Div13"])))
            i=i+1
        except:
            test=False
    f.close()
def AfficherListe(adr):
         fen.lw.clear()
         f=open(adr,"r")
         ch=f.readline()
         if ch=="":
             fen.lw.addItem("Aucun Nombre dans le fichier :"+adr)
         else:
             while len(ch)!=0:
                 ch=ch[:len(ch)-1]
                 fen.lw.addItem(ch)
                 ch=f.readline()
             f.close()
         
def Lister():
    cb=fen.cb.currentIndex()
    if cb==0:
        QMessageBox.critical(fen,"erreur","You Need to choose At least one word from yhe combobox") 
    else:
        adr=fen.cb.currentText()
        AfficherListe(adr)

app = QApplication([])
fen = loadUi ("Interface_Affichage.ui")
fen.show()
fen.btn1.clicked.connect (Afficher )
fen.btn2.clicked.connect (Lister)
app.exec_()
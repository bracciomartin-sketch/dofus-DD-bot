
import sys
from PyQt5 import QtWidgets 
from PyQt5.QtCore import *
from PyQt5.QtGui import QPixmap
from PyQt5.QtWidgets import QMainWindow, QApplication, QStackedWidget, QWidget
from PyQt5.uic import loadUi
from coordonnees import Donnees
from cycledd import CyclesDD
from initiate import InitImages
from objets import Objets_Elevage
#import keyboard 
import cv2
from test import TestAll
import time
import pyautogui
import pytesseract
from paths import img_path, ui_path


def printmain(message):
    mainwindow.txtbrowser.append(message)

class MainWindow(QMainWindow):
    def __init__(self):
        super(MainWindow,self).__init__()
        loadUi(ui_path("MainWindow.ui"),self)
        self.title = "ToyElevage V5"
        widget.setWindowTitle(self.title)
        flags = Qt.WindowFlags(Qt.WindowStaysOnTopHint)
        widget.setWindowFlags(flags)
        
        self.coord= Donnees()
        self.InitUI()
        
        
        screen_resolution = app.desktop().screenGeometry()
        width, height = screen_resolution.width(), screen_resolution.height()
        self.testit()
    def testit(self):
        val = self.chbox_emotes.isChecked()

        if val == 1:
            print("It was on, go out")
            self.chbox_emotes.setChecked(False)

        elif val == 0:
            print("It was out, put on")
            self.chbox_emotes.setChecked(True)
        #val = self.chbox_emotes.setChecked()
        print("wtf",val)
    def InitUI(self):
        
        """ BOUTONS """
        self.btn_start.clicked.connect(self.start)
        self.btn_pause.clicked.connect(self.pause)
        self.btn_init.clicked.connect(self.init)
        self.btn_test.clicked.connect(self.test)
        self.btn_options_adv.clicked.connect(self.options_adv)
        #self.btn_save.clicked.connect(self.testit)
        self.btn_save.clicked.connect(self.save_options)
        self.btn_exit.clicked.connect(self.exit)
        
        """ OPTIONS """
        # Enclos
        self.lst_enclos = ["Enclos 1","Enclos 2","Enclos 3"]
        for i in range(len(self.lst_enclos)):
            self.cmb_enclos.addItem(self.lst_enclos[i])

        # Générations 
        self.lst_generation = [1,2,3,4,5,6,7,8,9,10]
        for i in range(10):
            self.cmb_generation.addItem(str(self.lst_generation[i]))
        #self.cmb_generation.setCurrentIndex(9)
        
        # Objets
        self.lst_efficacite_objet = [10,30,50,70,90,110,120,200]
        for i in range(len(self.lst_efficacite_objet)):
            self.cmb_objet.addItem(str(self.lst_efficacite_objet[i]))
        #self.cmb_objet.setCurrentIndex(len(lst_efficacite_objet)-1)

        # Nombre d'objets
        self.lst_nmb_objets = [5,6]
        for i in range(len(self.lst_nmb_objets)):
            self.cmb_nmb_objets.addItem(str(self.lst_nmb_objets[i]))
        # Vitesse     3 SPINBOXES      
        # Ratio 
        # Nombre de couples 


        widget.setGeometry(10,40,330,440)
        self.txtbrowser.append("Hello l'ami. \nBienvenue dans le bot ToyElevage. \nPour que le Bot fonctionne le compte doit être connecté et placé devant la porte de l'enclos.")
        
        
        
        #self.init_comboboxes()
        self.default_options()



    def init_comboboxes(self):
        

        
        """ Générations """
        for i in range(10):
            self.cmb_generation.addItem(str(i+1))
        #self.cmb_generation.setCurrentIndex(9)
        
        """ Objets """
        lst_efficacite_objet = [10,30,50,70,90,110,120,200]
        for i in range(len(lst_efficacite_objet)):
            self.cmb_objet.addItem(str(lst_efficacite_objet[i]))
        #self.cmb_objet.setCurrentIndex(len(lst_efficacite_objet)-1)

        """ Nombre d'objets"""
        lst_nmb_objets = [5,6]
        for i in range(len(lst_nmb_objets)):
            self.cmb_nmb_objets.addItem(str(lst_nmb_objets[i]))
        """ Vitesse """
        """ Ratio """
        
        """ Nombre de couples """
    """Afficher les options dans le .txt """
    def default_options(self):
        #Obtenir toutes les données des options
        values = self.coord.get_txt_data("options.txt","all")
        print("Valeurs options",values)

        # Enclos
        for i in range (len(self.lst_enclos)):
            if values["Enclos"] == self.lst_enclos[i]:
                self.cmb_enclos.setCurrentIndex(i)
                print("Test gen",i)
                break

        # Generation
        for i in range(len(self.lst_generation)):
            if values["Generation"] == self.lst_generation[i]:
                self.cmb_generation.setCurrentIndex(i)
                print("Test gen",i)

                break
        

        # Objets"""
        for i in range(len(self.lst_efficacite_objet)):
            if values["Objet"] == self.lst_efficacite_objet[i]:
                self.cmb_objet.setCurrentIndex(i)
                print("Test gen",i)

                break
        
     
        # Nombre d'objets
        for i in range(len(self.lst_nmb_objets)):
            if values["Nmb objets"] == self.lst_nmb_objets[i]:
                self.cmb_nmb_objets.setCurrentIndex(i)
                print("Test gen",i)

                break
        

        #Confidence
        self.spinb_ratio.setValue(values["Confidence"])

        #Delay machine
        self.spinb_vitesse.setValue(values["Delay mach"])

        #Nombre de couples
        self.spinb_nmb_couples.setValue(values["Nmb couples"])
       
        #Emotes
        print("pourquoi?",values["Emotes"])
        print(type(values["Emotes"]))
      
        
        if values["Emotes"] == 1:
            print("TRUE")
            self.chbox_emotes.setChecked(False)
        elif values["Emotes"] == 0:
            print("False")
            self.chbox_emotes.setChecked(True)
        

        

        self.generation = values["Generation"]
        self.objet = values["Objet"]
        self.vitesse = values["Delay mach"]
        self.ratio = values["Confidence"]
        self.nmb_couples = values["Nmb couples"]

    def save_options(self):
        self.save_current_options()
        print("1: ",self.nmb_objets)
        print("2: ",self.emotes)
        self.coord.save_txt_data("options.txt","all", ["Option1",self.objet,self.nmb_objets,self.generation,str(self.vitesse),str(self.nmb_couples),str(self.ratio),self.emotes])
        
    def save_current_options(self):
        self.generation = self.cmb_generation.currentText()
        self.objet = self.cmb_objet.currentText()
        self.nmb_objets = self.cmb_nmb_objets.currentText()
        self.vitesse = self.spinb_vitesse.value()
        self.ratio = self.spinb_ratio.value()
        self.nmb_couples = self.spinb_nmb_couples.value()
        
        tmp_emotes = self.chbox_emotes.isChecked()
        if tmp_emotes == True:
            self.emotes = 1
        elif tmp_emotes == False:
            self.emotes = 0 
        
        self.txtbrowser.append("-------------------------------- ")
        self.txtbrowser.append("|  Les options choisis sont:  | ")
        self.txtbrowser.append("-------------------------------- ")
        self.txtbrowser.append("Génération:" + str(self.generation))
        self.txtbrowser.append("Objets: "+ self.objet)
        self.txtbrowser.append("Nombre Objets: "+ self.nmb_objets)
        self.txtbrowser.append("Vitesse: " + str(self.vitesse))
        self.txtbrowser.append("Ratio " + str(self.ratio))
        self.txtbrowser.append("Nombre de couples: "+ str(self.nmb_couples))
        self.txtbrowser.append("Emotes: " + str(self.emotes))    


        

    """Start the cycle """
    def start(self):
        self.disable_btn()
        
        self.save_current_options()
        self.click_,self.zones_,self.objets_,self.options_ = self.coord.get_all_coord()
        
        #self.options_["Delay mach"] = self.options_["Delay mach"]/1000
        #self.options_["Confidence"] = self.options_["Confidence"]/100

        self.cycle = CyclesDD(self.click_,self.zones_,self.objets_,self.options_)
        #list_fct = [self.cycle.etape1(),self.cycle.etape2(),self.cycle.etape3(),self.cycle.etape4(),self.cycle.etape5(),self.cycle.etape6(),self.cycle.etape7(),self.cycle.etape8(),self.cycle.etape8_bis,self.cycle.etape9(),self.cycle.etape10(),self.cycle.etape12(),self.cycle.etape13(),self.cycle.ACCOUPLEMENT()]

        print("wayaaaaaaaa")
        #optionsadvwindow.list_etapes[0]
        if optionsadvwindow.list_etapes[0] == True:
            print("Etape 1 ok")
            self.cycle.etape1()
        if optionsadvwindow.list_etapes[1] == True:
            print("Etape 2 ok")
            self.cycle.etape2()
        if optionsadvwindow.list_etapes[2] == True:
            print("Etape 3 ok")
            self.cycle.etape3()
        if optionsadvwindow.list_etapes[3] == True:
            print("Etape 4 ok")
            self.cycle.etape4()
        if optionsadvwindow.list_etapes[4] == True:
            print("Etape 5 ok")
            self.cycle.etape5()

            
        if optionsadvwindow.list_etapes[5] == True:
            print("Etape 6 ok")
            self.cycle.etape6()
        if optionsadvwindow.list_etapes[6] == True:
            print("Etape 7 ok")
            self.cycle.etape7()
        if optionsadvwindow.list_etapes[7] == True:
            print("Etape 8 ok")
            self.cycle.etape8()
        if optionsadvwindow.list_etapes[8] == True:
            print("Etape 9 ok")
            self.cycle.etape9()
        if optionsadvwindow.list_etapes[9] == True:
            print("Etape 10 ok")
            self.cycle.etape10()
        if optionsadvwindow.list_etapes[10] == True:
            print("Etape 11 ok")
            self.cycle.etape11()


        if optionsadvwindow.list_etapes[11] == True:
            print("Etape 12 ok")
            self.cycle.etape12()
        if optionsadvwindow.list_etapes[12] == True:
            print("Etape 13 ok")
            self.cycle.etape13()
        if optionsadvwindow.list_etapes[13] == True:
            print("Etape 14 ok")
            self.cycle.etape14()

       
        self.enable_btn()


    def pause(self):
        pass
    def init(self):
        widget.setGeometry(10,40,330,440)
        widget.setCurrentIndex(1)
    def test(self):
        widget.setGeometry(10,40,330,440)
        widget.setCurrentIndex(2)
        pass
    def options_adv(self):
        widget.setGeometry(10,40,280,420)
        widget.setCurrentIndex(3)
        pass
    def enable_btn(self):
        self.btn_start.setDisabled(False)
        self.btn_pause.setDisabled(False)
        self.btn_init.setDisabled(False)
        self.btn_test.setDisabled(False)
        self.btn_options_adv.setDisabled(False)
        self.btn_save.setDisabled(False)
        self.btn_exit.setDisabled(False)
        self.cmb_generation.setDisabled(False)
        self.cmb_objet.setDisabled(False)
        self.spinb_vitesse.setDisabled(False)
        self.spinb_ratio.setDisabled(False)
        self.spinb_nmb_couples.setDisabled(False)
        pass
    def disable_btn(self):
        self.btn_start.setDisabled(True)
        self.btn_pause.setDisabled(True)
        self.btn_init.setDisabled(True)
        self.btn_test.setDisabled(True)
        self.btn_options_adv.setDisabled(True)
        self.btn_save.setDisabled(True)
        self.btn_exit.setDisabled(True)
        self.cmb_generation.setDisabled(True)
        self.cmb_objet.setDisabled(True)
        self.spinb_vitesse.setDisabled(True)
        self.spinb_ratio.setDisabled(True)
        self.spinb_nmb_couples.setDisabled(True)
        pass
    def exit(self):
        sys.exit()
class InitWindow(QWidget):
    def __init__(self):
        super(InitWindow,self).__init__()
        loadUi(ui_path("InitWindow.ui"),self)
        self.initUI()   
        self.initiate_ = InitImages()
    def initUI(self):
        self.btn_auto.clicked.connect(self.automatic)
        self.btn_manuel.clicked.connect(self.manuel)
        self.btn_retour.clicked.connect(self.retour)
        self.txtbrowser.append("Hello l'ami. \nBienvenue dans l'initialisation.\n")
        self.txtbrowser.append("AUTOMATIQUE: Les images ")
        self.txtbrowser.append("Vérifiez que la barre de l'enclos est bien sur /Tous types/")
        self.txtbrowser.append("ORDRE DES OBJETS D'ELEVAGE ")
        self.txtbrowser.append("Foudroyeur|Dragofesse|Baffeur|Caresseur|Mangeoire|Abreuvoir")
        

    def automatic(self):
        """ Toutes les fenetres dofus fermées. Inventaire fermé mais sur l'onglet consommables """

        """ !!! ATTENTION !!! Objets dans l'ordre """
        """Commence par prendre les caractéristiques via l'enclos """
        """ "foudroyeur","dragofesse","baffeur","caresseur","mangeoire","abreuvoir" """
        widget.hide()   
        time.sleep(2) 
        self.initiate_.total_get_carac()
        self.txtbrowser.append("Obtention des caracteristiques!")
        print("Obtention des caracteristiques!")
        time.sleep(2)
        self.initiate_.total_get_objets()
        self.txtbrowser.append("Obtention des objets d'elevage!")
        print("Obtention des objets d'elevage!")
        time.sleep(2)
        widget.show()
        

        """list1 = ["tous_types","monture_sans_nom","monture_a_entrainer","monture_speciale","vos_dragodindes","monture_male","monture_femelle","monture_feconde"]
        list2 = ["monture_non_feconde","monture_sterile","besoin_de_maturite","monture_fecondee","serenite_positive","serenite_negative","serenite_moyenne","besoin_damour"]
        list3 = ["amour_suffisant","besoin_dendurance","endurance_suffisante","besoin_denergie","energie_au_maximum","monture_venant_de_naitre","monture_montable","monture_non_fatiguee"]
        list4 = ["besoin_denergie","energie_au_maximum","monture_venant_de_naitre","monture_montable","monture_non_fatiguee","monture_100_fatiguee","monture_moins50_fatiguee","monture_plus50_fatiguee"]

        image1 = cv2.imread(img_path('options1.png'))
        image2 = cv2.imread(img_path('options2.png'))
        image3 = cv2.imread(img_path('options3.png'))
        image4 = cv2.imread(img_path('options4.png'))
        im.cut_images(8,1,image1,list1)
        im.cut_images(8,1,image2,list2)
        im.cut_images(8,1,image3,list3)
        im.cut_images(8,1,image4,list4)
        """
        self.txtbrowser.append("Initiation automatique fini. Vérifiez dans l'onglet Test si tout fonctionne bien.")


        pass
    def manuel(self):
        widget.setGeometry(10,40,300,290)
        widget.setCurrentIndex(4)
        
    def retour(self):
        print("Retour")
        widget.setGeometry(10,40,330,440)
        widget.setCurrentIndex(0)
class ManuelInitWindow(QWidget):
    def __init__(self):
        super(ManuelInitWindow,self).__init__()
        loadUi(ui_path("ManuelInitWindow.ui"),self)
        pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files (x86)\Tesseract-OCR\tesseract.exe"

        self.coord = Donnees()
        self.etat = 0
        self.filename = None
        self.initUI() 
    def initUI(self):
        self.btn_change.clicked.connect(self.change)
        self.btn_action.clicked.connect(self.action)
        self.btn_retour.clicked.connect(self.retour)
        self.rbtn_points.setChecked(True)
        self.lbl_resultat.setText("Resultat")
        
        self.options = self.coord.get_txt_data("options.txt","all")
        self.confi = self.options["Confidence"]/100
        print("OPTIONS",self.options)
        
    def check_rbtn(self):
        # checking if it is checked
        if self.rbtn_points.isChecked() == True:
            self.look_up = self.comb_points.currentText()
            self.filename = "coord.txt"
            self.etat = 1
            pass
        elif self.rbtn_zones.isChecked()== True:
            self.look_up = self.comb_zones.currentText()
            self.filename = "zones.txt"
            self.etat = 2
            pass
        elif self.rbtn_images.isChecked()== True:
            self.look_up = self.comb_images.currentText()
            self.filename = "images"
            self.etat = 3
            pass
        elif self.rbtn_objets.isChecked()== True:
            self.look_up = self.comb_objets.currentText()
            self.filename = "objets.txt"
            self.etat = 4
            pass
        print(self.look_up)

    def action(self):
        self.check_rbtn()
        self.action = 1
        widget.hide()
        time.sleep(1)
        if self.filename == "coord.txt":
            if  self.look_up[:8] == "Etable -":
                print("On recherche option Etable")
                val = self.coord.get_txt_data("coord.txt","Fleche etable")
                pyautogui.moveTo(val)
                pyautogui.click(val)
            
            elif self.look_up[:8] == "Enclos -":
                val = self.coord.get_txt_data("coord.txt","Fleche enclos")
                pyautogui.moveTo(val)
                pyautogui.click(val)
                print("On recherche option Enclos")
                
            elif self.look_up[:12] == "Inventaire -":
                val =self.coord.get_txt_data("coord.txt","Fleche inventaire")
                pyautogui.moveTo(val)
                pyautogui.click(val)
                print("On recherche option Inventaire") 
            val = self.coord.get_txt_data(self.filename,self.look_up)
            pyautogui.moveTo(val)
            pyautogui.click(val)
            

        elif self.filename == "zones.txt":
            if self.look_up == "Zone options":
                val = self.coord.get_txt_data("coord.txt","TT enclos")
                pyautogui.moveTo(val)
                pyautogui.click(val)
                time.sleep(1)
            val = self.coord.get_txt_data(self.filename,self.look_up)
            pyautogui.screenshot(img_path(self.look_up +".png"),region=val)
            print(self.look_up)
            print(val)
            pix_zone = QPixmap(img_path(self.look_up + ".png"))
            self.lbl_resultat.setPixmap(pix_zone)
            if self.look_up == "Zone chiffre serenite":
                img = cv2.imread(img_path("Zone chiffre serenite.png"))
                gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
                thresh = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY | cv2.THRESH_OTSU)[1]
                text = pytesseract.image_to_string(thresh, config='--psm 6')
                print(text)
                self.lbl_nmb_seren.setText(text)

        elif self.filename == "images":
            list_obj = ["Foudroyeur","Dragofesse","Baffeur","Caresseur","Mangeoire","Abreuvoir"]
            if self.look_up not in list_obj:
                print("Besoin de click TT enclos") 
                count = 0
                TTenc = self.coord.get_txt_data("coord.txt","TT enclos")
                zone_enclos = self.coord.get_txt_data("zones.txt","Zone enclos")
                pyautogui.moveTo(TTenc)
                pyautogui.click(TTenc)
                while(True):
                    val = pyautogui.locateCenterOnScreen(img_path(self.look_up+".png"), region = zone_enclos, confidence = self.confi)
                    if val != None :
                        time.sleep(0.1)
                        pyautogui.moveTo(val)
                        break
                    else:
                        time.sleep(0.2)
                        pyautogui.scroll(-200)
                        time.sleep(0.1)
                        pyautogui.scroll(-200)
                        time.sleep(0.2)
                        print("Pas trouvé")
                        count += 1
                    if count > 3:
                        print("Didnt found it")
                        break
               
            else:
                val = pyautogui.locateOnScreen(img_path(self.look_up + ".png"),confidence = self.confi )

                print("Image:",val)
                pyautogui.moveTo(val)
        elif self.filename == "objets.txt":
            len_ = len(self.look_up)
            if self.look_up[len_-1] == "b":
                buffer_pos = self.look_up[:len_-1] + 'a'
                val = self.coord.get_txt_data(self.filename,buffer_pos)
                pyautogui.moveTo(val)
                pyautogui.click(val)
            val = self.coord.get_txt_data(self.filename,self.look_up)
            pyautogui.moveTo(val)
            
        time.sleep(1)
        widget.show()
    def change(self):
        self.check_rbtn()
        self.action = 2
        time.sleep(1)
        self.disable_btn()
        print("fdfqs",self.look_up[0:8])
        if self.filename == "coord.txt":
            if  self.look_up[:8] == "Etable -":
                print("On recherche option Etable")
                val = self.coord.get_txt_data("coord.txt","Fleche etable")
                pyautogui.moveTo(val)
                pyautogui.click(val)
            
            elif self.look_up[:8] == "Enclos -":
                val = self.coord.get_txt_data("coord.txt","Fleche enclos")
                pyautogui.moveTo(val)
                pyautogui.click(val)
                print("On recherche option Enclos")
                
            elif self.look_up[:12] == "Inventaire -":
                val =self.coord.get_txt_data("coord.txt","Fleche inventaire")
                pyautogui.moveTo(val)
                pyautogui.click(val)
                print("On recherche option Inventaire")
        time.sleep(0.5)
        widget.setWindowOpacity(0.5)
        widget.showFullScreen()

    
    def mouseReleaseEvent(self,event):
        #CLICK COORD 
        if event.button() & Qt.LeftButton:
            if self.etat == 1:
                self.release = pyautogui.position()
                print("Mouse event etat 1 (point)")
                print("hello",self.release)
                
                if self.release == self.press:
                                      
                    print("rel",self.release)
                    time.sleep(1)
                    self.coord.save_txt_data(self.filename,self.look_up,self.release)
                    self.etat = 0
                    time.sleep(0.5)

                    


                    widget.setWindowOpacity(1)
                    widget.showNormal()
                    self.enable_btn()
            elif self.etat == 2:
                self.release = pyautogui.position()
                print("Mouse event etat 2 (zones)")
                if self.release != self.press:
                    x_ = self.release.x - self.press.x
                    y_ = self.release.y - self.press.y
                    buf = [self.press.x,self.press.y,x_,y_]

                    self.coord.save_txt_data(self.filename,self.look_up,buf)

                    self.etat = 0
                    time.sleep(0.5)
                    widget.setWindowOpacity(1)
                    widget.showNormal()
                    self.enable_btn()
            elif self.etat == 3:
                self.release = pyautogui.position()
                if self.release != self.press:
                    image  = img_path(self.look_up + ".png")
                    x_ = self.release.x - self.press.x
                    y_ = self.release.y - self.press.y
                    buf = [self.press.x,self.press.y,x_,y_]

                    widget.setWindowOpacity(1)
                    widget.showNormal()
                    widget.hide()
                    time.sleep(1)
                    pyautogui.screenshot(image,region=buf)
                    
                    widget.show()
                    self.enable_btn()
            elif self.etat == 4:
                self.release = pyautogui.position()
                if self.release != self.press:
                    image  = img_path(self.look_up + ".png")
                    x_ = self.release.x - self.press.x
                    y_ = self.release.y - self.press.y
                    buf = [self.press.x,self.press.y,x_,y_]

                    widget.setWindowOpacity(1)
                    widget.showNormal()
                    widget.hide()
                    time.sleep(1)
                    pyautogui.screenshot(image,region=buf)
                    
                    widget.show()
                    self.enable_btn()
        """
        #SCREEN ZONE 
        elif event.button() & Qt.LeftButton & (self.etat == 2):
            self.release = pyautogui.position()
            print("Mouse event etat 2 (zones)")
            if self.release != self.press:
                x_ = self.release.x - self.press.x
                y_ = self.release.y - self.press.y
                buf = [self.press.x,self.press.y,x_,y_]

                self.coord.save_txt_data(self.filename,self.look_up,buf)

                self.etat = 0
                time.sleep(0.5)
                widget.setWindowOpacity(1)
                widget.showNormal()
        #FIND IMAGE
        elif event.button() & Qt.LeftButton & (self.etat == 3):
            self.release = pyautogui.position()
            if self.release != self.press:
                image  = img_path(self.look_up + ".png")
                x_ = self.release.x - self.press.x
                y_ = self.release.y - self.press.y
                buf = [self.press.x,self.press.y,x_,y_]

                widget.setWindowOpacity(1)
                widget.showNormal()
                widget.hide()
                time.sleep(1)
                pyautogui.screenshot(image,region=buf)
                
                widget.show()
        #CLICK POS OBJECTS
        elif event.button() & Qt.LeftButton & (self.etat == 4):
            self.release = pyautogui.position()
            if self.release != self.press:
                image  = img_path(self.look_up + ".png")
                x_ = self.release.x - self.press.x
                y_ = self.release.y - self.press.y
                buf = [self.press.x,self.press.y,x_,y_]

                widget.setWindowOpacity(1)
                widget.showNormal()
                widget.hide()
                time.sleep(1)
                pyautogui.screenshot(image,region=buf)
                
                widget.show()
        """



    def mousePressEvent(self,event):
        if event.buttons() & Qt.LeftButton & (self.filename != None):
            self.press = pyautogui.position()
    def disable_btn(self):

        self.rbtn_points.setDisabled(True)
        self.comb_points.setDisabled(True)
        self.rbtn_zones.setDisabled(True)
        self.comb_zones.setDisabled(True)
        self.rbtn_images.setDisabled(True)
        self.comb_images.setDisabled(True)
        self.rbtn_objets.setDisabled(True)
        self.comb_objets.setDisabled(True)
        self.btn_change.setDisabled(True)
        self.btn_action.setDisabled(True)
        self.btn_retour.setDisabled(True)
        pass
    def enable_btn(self):


        self.rbtn_points.setDisabled(False)
        self.comb_points.setDisabled(False)
        self.rbtn_zones.setDisabled(False)
        self.comb_zones.setDisabled(False)
        self.rbtn_images.setDisabled(False)
        self.comb_images.setDisabled(False)
        self.rbtn_objets.setDisabled(False)
        self.comb_objets.setDisabled(False)
        self.btn_change.setDisabled(False)
        self.btn_action.setDisabled(False)
        self.btn_retour.setDisabled(False)
        pass
    def retour(self):
        print("Retour")
        widget.setGeometry(10,40,330,440)
        widget.setWindowOpacity(1)
        #widget.showMaximized()
        widget.setCurrentIndex(1)
class TestWindow(QWidget):
    def __init__(self):
        super(TestWindow,self).__init__()
        loadUi(ui_path("TestWindow.ui"),self)
        self.initUI()
        self.test_ = TestAll()
        self.objets_ = Objets_Elevage()
    
    def initUI(self):
        self.btn_points.clicked.connect(self.points)
        self.btn_images.clicked.connect(self.images)
        self.btn_zones.clicked.connect(self.zones)
        self.btn_deposer_objets.clicked.connect(self.deposer_objets)
        self.btn_retirer_objets.clicked.connect(self.retirer_objets)
        self.btn_retour.clicked.connect(self.retour)
        self.txtbrowser.append("Hello l'ami. \nBienvenue dans les tests.\n")
        self.txtbrowser.append("POINTS: Va vérifier chaque point click nécessaire pour faire fonctionner le bot.\n")
        self.txtbrowser.append("IMAGES: Va vérifier que chaque toutes les parties de l'étable et l'inventaire sont reconnu.\n")
        self.txtbrowser.append("ZONES: Va prends une photo des différentes zones sélectionnées. \n")
        self.txtbrowser.append("DEPOSE LES OBJETS: Le type d'objet doit être choisi.\n")
        self.txtbrowser.append("RETIRE LES OBJETS: Le type d'objet doit être choisi.\n")
        
        #8self.cmb_objets.addItem("Foudoyeur")
        #self.cmb_objets.addItem("Dragofesse")
        #self.cmb_objets.addItem("Caresseur")
        #self.cmb_objets.addItem("Baffeur")
        #self.cmb_objets.addItem("Abreuvoir")
        #self.cmb_objets.addItem("Mangeoire")


        self.cmb_objets.setCurrentIndex(1)
    def points(self):
        print("points")
        time.sleep(3)
        self.test_.test_buttons()
        time.sleep(1)()
        widget.show()
        time.sleep(1)

    def images(self):
        print("images")
        time.sleep(3)
        self.test_.test_images()
        time.sleep(1)
        widget.show()
    def zones(self):
        print("zones")
        """ La fenetre Dofus doit être ouverte. toutes les fenetres du jeux fermé, cependant pour l'inventaire le choix doit déjà être placé sur consommables """
        time.sleep(1)
        self.test_.test_zones()
        time.sleep(1)
        widget.show()
    def deposer_objets(self):
        self.disable_btn()
        self.objets_.drop_items(self.cmb_objets.currentText(),int(self.cmb_nmb.currentText()))
        
        print("Deposer objets")
        self.enable_btn()
    def retirer_objets(self):
        self.disable_btn()
        print('Retirer objets')
        
        self.objets_.remove_items(int(self.cmb_nmb.currentText()))
        self.enable_btn()
    def enable_btn(self):
        self.btn_points.setDisabled(False)
        self.btn_images.setDisabled(False)
        self.btn_zones.setDisabled(False)
        self.btn_deposer_objets.setDisabled(False)
        self.btn_retirer_objets.setDisabled(False)
        self.btn_retour.setDisabled(False)
    def disable_btn(self):
        self.btn_points.setDisabled(True)
        self.btn_images.setDisabled(True)
        self.btn_zones.setDisabled(True)
        self.btn_deposer_objets.setDisabled(True)
        self.btn_retirer_objets.setDisabled(True)
        self.btn_retour.setDisabled(True)
        
    def retour(self):
        print("Retour")
        widget.setGeometry(10,40,330,440)
        widget.setCurrentIndex(0)
    
class OptionsAdvWindow(QWidget):
    def __init__(self):
        super(OptionsAdvWindow,self).__init__()
        loadUi(ui_path("OptionsAdvWindow.ui"),self)
        self.initUI()
    def initUI(self):
        self.btn_retour.clicked.connect(self.retour)
        self.btn_save.clicked.connect(self.save)
        pass
    def save(self):
        
        etape_1 = self.chbox_1.isChecked()
        etape_2 = self.chbox_2.isChecked()
        etape_3 = self.chbox_3.isChecked()
        etape_4 = self.chbox_4.isChecked()
        etape_5 = self.chbox_5.isChecked()
        etape_6 = self.chbox_6.isChecked()
        etape_7 = self.chbox_7.isChecked()
        etape_8 = self.chbox_8.isChecked()
        etape_9 = self.chbox_9.isChecked()
        etape_10 = self.chbox_10.isChecked()
        etape_11 =self.chbox_11.isChecked()
        etape_12 = self.chbox_12.isChecked()
        etape_13 = self.chbox_13.isChecked()
        etape_14 = self.chbox_14.isChecked()
        etape_15 = self.chbox_15.isChecked()

        self.list_etapes = [etape_1,etape_2,etape_3,etape_4,etape_5,etape_6,etape_7,etape_8,etape_9,etape_10,etape_11,etape_12,etape_13,etape_14,etape_15]
        print("List %s ",self.list_etapes)
        print("Save Options Adv")
    def retour(self):
        print("Retour")
        widget.setGeometry(10,40,330,440)
        widget.setCurrentIndex(0)
if __name__ == '__main__':
    app = QApplication(sys.argv)

widget = QStackedWidget()


mainwindow = MainWindow()
initwindow = InitWindow()
testwindow = TestWindow()
optionsadvwindow = OptionsAdvWindow()
manuelinitwindow = ManuelInitWindow()
widget.addWidget(mainwindow)
widget.addWidget(initwindow)
widget.addWidget(testwindow)
widget.addWidget(optionsadvwindow)
widget.addWidget(manuelinitwindow)
widget.show()




try:
    app.exec_()
    
except  :
    print("Error")


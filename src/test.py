import pyautogui
import time
import pytesseract
import cv2
from pynput.keyboard import Key, Controller
from colorama import init, Fore, Back, Style
from coordonnees import Donnees
from paths import img_path


class TestAll(object):
    def __init__(self):
        # Initiation necessaire
        init(autoreset=True)
        pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files (x86)\Tesseract-OCR\tesseract.exe"
        self.key = Controller()

        #self.genetaion = generation
        #self.objet = objet
        self.delay_mach = 2 #secondes
        #self.nmb_couples = nmb_couples
        """
        #Valeurs à déterminer
        self.limit = 500
        self.generation = 1
        self.reaction_hum =  1 #secondes
        self.delay_mach = 1 #secondes
        self.nmb_couples = 125
        self.eff_obj = 200
        self.ecran = "1980x1080"
        self.enclos = "brakmar"
        """


        print(Style.NORMAL + Back.WHITE + Fore.CYAN + "[Initiation] session FONCTIONS ")
        self.t = 0

        self.init_coord()
    """ Fonction qui initialise les coordonnees de l'ecran """
    def init_coord(self):

        coord = Donnees()
        self.coord_screen,self.coord_zones,self.coord_objets,self.coord_options = coord.get_all_coord()

        self.delay_mach = self.coord_options["Delay mach"]/1000
        self.confidence = self.coord_options["Confidence"]/100
 

        print("points",self.coord_screen)
        print("zones",self.coord_zones)
        print("objets",self.coord_objets)
        print("Options",self.coord_options)

    """ On prend un screenshot de chaque Zone. Ceci peut etre affiche plus tard"""
    def test_zones(self):
        """ Toutes les fenetres fermées avec option "consommables pour l'inventaire" """
        pyautogui.moveTo(self.coord_screen["Porte"])
        pyautogui.click(self.coord_screen["Porte"])
        time.sleep(2)
        pyautogui.moveTo(self.coord_screen["Etable 1"])
        pyautogui.click(self.coord_screen["Etable 1"])
        time.sleep(1)
        pyautogui.screenshot(img_path("zone_etable.png"),region=self.coord_zones["Zone etable"])
        time.sleep(1)
        pyautogui.screenshot(img_path("zone_enclos.png"),region=self.coord_zones["Zone enclos"])
        time.sleep(1)
        pyautogui.screenshot(img_path("zone_dd_anonyme.png"),region=self.coord_zones["Zone DD Anonyme"])

        pyautogui.moveTo(self.coord_screen["TT enclos"])
        pyautogui.click(self.coord_screen["TT enclos"])
        time.sleep(1)
        pyautogui.screenshot(img_path("zone_options.png"),region=self.coord_zones["Zone options"])
        time.sleep(1)
        pyautogui.screenshot(img_path("zone chiffre serenite.png"),region=self.coord_zones["Zone chiffre serenite"])
        time.sleep(1)
        pyautogui.moveTo(self.coord_screen["Quitter"])
        pyautogui.click(self.coord_screen["Quitter"])
        time.sleep(1)
        self.key.press('i')
        time.sleep(0.1)
        self.key.release('i')
        time.sleep(2)
        pyautogui.screenshot(img_path("zone_objets.png"),region=self.coord_zones["Zone objets"])
        time.sleep(1)
        pyautogui.screenshot(img_path("zone_objets.png"),region=self.coord_zones["Zone inventaire"])

    """Two function to find and find-click image"""
    def find_image(self,image,zone,confidence ):
            image = img_path(image + ".png")
            time.sleep(0.5)
            print(self.coord_zones[zone])
            count = 0
            pyautogui.scroll(300)
            time.sleep(0.1)
            pyautogui.scroll(300)
            time.sleep(0.1)
            pyautogui.scroll(300)
            time.sleep(0.3)

            while(True):
                coord = pyautogui.locateCenterOnScreen(image, region = self.coord_zones[zone], confidence = confidence)
                #coord = pyautogui.locateCenterOnScreen(image, region = self.coord_screen[zone],confidence = 0.8)
                print(coord)
                time.sleep(0.2)
                if coord != None :
                    time.sleep(0.1)
                    pyautogui.moveTo(coord)


                    return (True,coord)

                else:
                    time.sleep(0.2)
                    pyautogui.scroll(-200)
                    time.sleep(0.1)
                    pyautogui.scroll(-200)
                    time.sleep(0.2)
                    print("Pas trouvé")
                    count += 1
                if count >= 4:
                    return False,[0,0]
    def find_click_image(self,image,zone,confidence):
        etat,coord = self.find_image(image,zone,confidence)
        if etat == True:
            x,y = coord
            time.sleep(0.5)
            pyautogui.moveTo(x,y)
            pyautogui.click(x,y)
            return(True)
        else:
            print("Pas trouvé l'image")
            return False
    
    
    
    def test_serentite(self):
        pyautogui.screenshot(img_path("Zone chiffre serenite.png"),region=self.coord_zones["Zone chiffre serenite"])
        time.sleep(0.1)
        img = cv2.imread(img_path("Zone chiffre serenite.png"))
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        thresh = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY | cv2.THRESH_OTSU)[1]
        text = pytesseract.image_to_string(thresh, config='--psm 6')
        print(text)
        try :
            int_value = int(text)
            print(Style.BRIGHT + Back.GREEN + Fore.WHITE + "Valeur de la serenité: " + str(int_value))
        except:
            print(Style.BRIGHT + Back.RED + Fore.WHITE + "On ne sait pas lire la valeur")
    
    
    def test_seren_5(self):
        time.sleep(1)
        list = [img_path("Zone seren1.png"),img_path("zone seren2.png"),img_path("zone seren3.png"),img_path("zone seren4.png"),img_path("zone seren5.png")]

        pyautogui.moveTo(self.coord_screen["Etable 1"])
        pyautogui.click(self.coord_screen["Etable 1"])
        time.sleep(0.5)
        values = []
        for i in range(5):
            pyautogui.screenshot(list[i],region=self.coord_zones["Zone chiffre serenite"])
            self.key.press(Key.down)    
            time.sleep(0.1)
            self.key.release(Key.down)
            time.sleep(0.2)
            img = cv2.imread(list[i])
            val = pytesseract.image_to_string(img,config='digits')
            try :
                int_val = int(val)
                values.append(int_val)
            except:
                values.append(val)
            
            time.sleep(0.5)
        time.sleep(1)
        return(values)
    """ Verifie toutes les options des DD """
    def test_images(self):
        accurate = 0.9

        pyautogui.moveTo(self.coord_screen["Porte"])
        pyautogui.click(self.coord_screen["Porte"])
        time.sleep(1)
        list = ["Tous types","Monture sans nom","Monture a entrainer","Monture speciale","Vos dragodindes","Monture male","Monture femelle","Monture feconde"]
        list = list +["Monture non feconde","Monture sterile","Besoin de maturite","Monture fecondee","Serenite positive","Serenite negative","Serenite moyenne","Besoin d'amour"]
        list = list +["Amour suffisant","Besoin d'endurance","Endurance suffisante","Besoin d'energie","Energie au maximum","Monture venant de naitre","Monture montable","Monture non fatiguee"]
        list = list+ ["Besoin d'energie","Energie au maximum","Monture venant de naitre","Monture montable","Monture non fatiguee","Monture 100 fatiguee","Monture moins50 fatiguee","Monture plus50 fatiguee"]

        #Test image DD Anonyme et chiffre sérénité
        pyautogui.moveTo(self.coord_screen["Etable 1"])
        pyautogui.click(self.coord_screen["Etable 1"])
        time.sleep(0.3)
        image = "DD_anonyme"
        test = self.find_image(image,"Zone etable",confidence = 0.8)
        if test[0] == True:
            print(Style.NORMAL + Back.GREEN + Fore.WHITE + "On a trouvé [" + image + "]")
        else:
            print(Style.NORMAL + Back.RED + Fore.WHITE + "On a PAS trouvé [" + image + "]")

        time.sleep(1)
        self.test_serentite()
        mauvais = 0
        bon = 0
        buff_mauvais = []
        for i in range(len(list)):
            time.sleep(0.1)
            print("Recherche de: ",list[i])
            pyautogui.moveTo(self.coord_screen["TT enclos"])
            pyautogui.click(self.coord_screen["TT enclos"])
            time.sleep(0.2)
            test = self.find_click_image(list[i],"Zone enclos",accurate)
            if test == True:
                print(Style.NORMAL + Back.GREEN + Fore.WHITE + "On a trouvé [" + list[i] + "]")
                bon += 1
            else:
                print(Style.NORMAL + Back.RED + Fore.WHITE + "On a PAS trouvé [" + list[i] + "]")
                buff_mauvais.append(list[i])
                mauvais +=1


        print(Style.NORMAL + Back.RED + Fore.WHITE + "Resulat images final: Bon: " + str(bon) + " | Mauvais"+str(mauvais))
        print(Style.NORMAL + Back.RED + Fore.WHITE + "Les résultats mauvais sont: ", buff_mauvais)


    """ Recherche les 6 différents objets d'elevage dans l'inventaire """
    def test_objets(self):

        self.key.press('i')
        time.sleep(0.1)
        self.key.release('i')
        time.sleep(2*self.delay_mach)

        pyautogui.moveTo(self.coord_screen["Icone consommables"])
        time.sleep(0.1)
        pyautogui.click(self.coord_screen["Icone consommables"])
       
        list = ["foudroyeur","dragofesse","baffeur","caresseur","mangeoire","abreuvoir"]
        for x in range(len(list)):
            time.sleep(1)
            self.find_image(list[x],"Zone objets",0.8)

    """ Test chaque position ou on peut cliquer"""
    def test_buttons(self):


        pyautogui.moveTo(self.coord_screen["Porte"])
        pyautogui.click(self.coord_screen["Porte"])
        time.sleep(3*self.delay_mach)


        """ PLUS MOINS 3 TT ETABLE / ENCLOS"""
        pyautogui.moveTo(self.coord_screen["Plus"])
        pyautogui.click(self.coord_screen["Plus"])
        time.sleep(1)
        pyautogui.moveTo(self.coord_screen["Moins"])
        pyautogui.click(self.coord_screen["Moins"])
        time.sleep(0.5)
        pyautogui.moveTo(self.coord_screen["Plus"])
        pyautogui.click(self.coord_screen["Plus"])
        time.sleep(0.5)
        pyautogui.moveTo(self.coord_screen["Plus"])
        pyautogui.click(self.coord_screen["Plus"])
        time.sleep(1)

        pyautogui.moveTo(self.coord_screen["TT1 etable"])
        #pyautogui.click(self.coord_screen["TT1 etable"])
        time.sleep(1)
        
        pyautogui.moveTo(self.coord_screen["TT2 etable"])
        #pyautogui.click(self.coord_screen["TT2 etable"])
        time.sleep(1)
        

        pyautogui.moveTo(self.coord_screen["TT3 etable"])
        #pyautogui.click(self.coord_screen["TT3 etable"])
        time.sleep(1)
        

        pyautogui.moveTo(self.coord_screen["TT enclos"])
        #pyautogui.click(self.coord_screen["TT enclos"])
        time.sleep(1)
        


        """ FLECHE ETABLE """
        pyautogui.moveTo(self.coord_screen["Fleche etable"])
        pyautogui.click(self.coord_screen["Fleche etable"])
        time.sleep(0.1)
        pyautogui.moveTo(self.coord_screen["Etable - enclos"])
        time.sleep(1)
        pyautogui.moveTo(self.coord_screen["Etable - inventaire"])
        time.sleep(1)

        """ FLECHE ENCLOS """
        pyautogui.moveTo(self.coord_screen["Fleche enclos"])
        pyautogui.click(self.coord_screen["Fleche enclos"])
        time.sleep(0.1)
        pyautogui.moveTo(self.coord_screen["Enclos - etable"])
        time.sleep(1)
        pyautogui.moveTo(self.coord_screen["Enclos - inventaire"])
        time.sleep(1)

        """ FLECHE INVENTAIRE """
        pyautogui.moveTo(self.coord_screen["Fleche inventaire"])
        pyautogui.click(self.coord_screen["Fleche inventaire"])
        time.sleep(0.1)
        pyautogui.moveTo(self.coord_screen["Inventaire - etable"])
        time.sleep(1)
        pyautogui.moveTo(self.coord_screen["Inventaire - enclos"])
        time.sleep(1)

        """ EMPLACEMENT """
        pyautogui.moveTo(self.coord_screen["Etable 1"])
        pyautogui.click(self.coord_screen["Etable 1"])
        time.sleep(1)

        pyautogui.moveTo(self.coord_screen["Enclos 1"])
        pyautogui.click(self.coord_screen["Enclos 1"])
        time.sleep(1)

        pyautogui.moveTo(self.coord_screen["Quitter"])
        pyautogui.click(self.coord_screen["Quitter"])
        time.sleep(1)

        
    
    
    




if __name__ == '__main__':


    """ Interface Enclos doit être ouvert   """
    scan = TestAll()
    #scan.test_buttons()
    

    list = ["Tous types","Monture sans nom","Monture a entrainer","Monture speciale","Vos dragodindes","Monture male","Monture femelle","Monture feconde"]
    list = list +["Monture non feconde","Monture sterile","Besoin de maturite","Monture fecondee","Serenite positive","Serenite negative","Serenite moyenne","Besoin d'amour"]
    list = list +["Amour suffisant","Besoin d'endurance","Endurance suffisante","Besoin d'energie","Energie au maximum","Monture venant de naitre","Monture montable","Monture non fatiguee"]
    list = list+ ["Besoin d'energie","Energie au maximum","Monture venant de naitre","Monture montable","Monture non fatiguee","Monture 100 fatiguee","Monture moins50 fatiguee","Monture plus50 fatiguee"]
    print("leoooooooooo",list)



    time.sleep(20)
    """
    #OK
    time.sleep(2)
   
    scan.test_images()
    
    print("FIN IMAGES")
    time.sleep(2)
    
    #OK
    scan.test_buttons()
    print("FIN BOUTONS")
    time.sleep(2)
    """

    time.sleep(1)

    scan.test_objets()
    print("FIN OBJETS")
    time.sleep(2)
    

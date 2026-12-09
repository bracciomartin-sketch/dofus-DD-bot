import pyautogui
import time
import cv2
from pynput.keyboard import Key, Controller
from coordonnees import Donnees
from paths import img_path
class InitImages(object):
    """docstring for CutImage."""

    def __init__(self):
        super(InitImages, self).__init__()
        
        self.key = Controller()
        self.init_coord()

    """ Initialise les coordones de l'ecran """
    def init_coord(self):
        self.coord = Donnees()
        points,zones,objets,options = self.coord.get_all_coord()

        self.coord_screen = points
        self.coord_zones = zones
        self.coord_objets = objets
        self.coord_options = options

        self.delay_mach = options["Delay mach"]
        self.confidence = options["Confidence"]
        """
        if screen == "1920x1080":
            self.coord = {
              "taille ecran": "1920x1080",
              "TT enclos": [570,610],
              "zone options": [454,620,258,233],
              "zone objets": [1233,194,289,115],
              "porte": [874,490],
              "quitter": [1537,89],
              "icone consommables": [1368,133]
             }
        elif screen == "1360x768":
             self.coord = {
             "taille ecran": "1360x768",
             "TT enclos": [415,429],
             "zone options": [320,442,176,169],
             "porte": [625,345],
             "quitter": [1084,70],
             "icone consommables": [0,0]
             }
        elif screen == "perso":

        else:
             print("laisse tomber ton ecran pourri")"""
    
    """         CARACTERISTIQUES        """
    """ get_images() : Obtient les quatre differentes parties de options de l'enclos """
    """ Couple les 4 images en lignes pour avoir une image de chaque caracteristique """
    """ Fonction complete pour avoir les caractéristiques"""
    def total_get_carac(self):
        time.sleep(2)
        pyautogui.moveTo(self.coord_screen["Porte"])
        pyautogui.click(self.coord_screen["Porte"])
        time.sleep(3)
        """ Interface Enclos doit être ouvert   """
        self.get_images()
        self.cut_images_carac()
        time.sleep(2)
        pyautogui.moveTo(self.coord_screen["Quitter"])
        pyautogui.click(self.coord_screen["Quitter"])
        time.sleep(1)
    def get_images(self):
        pyautogui.moveTo(self.coord_screen["TT enclos"])
        pyautogui.click(self.coord_screen["TT enclos"])
        time.sleep(1)
        pyautogui.screenshot(img_path("DD_Anonyme.png"),region=self.coord_zones["Zone DD Anonyme"])
        time.sleep(1)
        pyautogui.screenshot(img_path("options1.png"),region=self.coord_zones["Zone options"])

        for i in range(8):
            time.sleep(0.1)
            self.key.press(Key.down)
            time.sleep(0.1)
            self.key.release(Key.down)
            time.sleep(0.1)

        pyautogui.screenshot(img_path("options2.png"),region=self.coord_zones["Zone options"])

        for i in range(8):
            time.sleep(0.1)
            self.key.press(Key.down)
            time.sleep(0.1)
            self.key.release(Key.down)
            time.sleep(0.1)
        pyautogui.screenshot(img_path("options3.png"),region=self.coord_zones["Zone options"])

        for i in range(3):
            time.sleep(0.1)
            self.key.press(Key.down)
            time.sleep(0.1)
            self.key.release(Key.down)
            time.sleep(0.1)
        pyautogui.screenshot(img_path("options4.png"),region=self.coord_zones["Zone options"])

        print("Photos Done.")
    def cut_images(self,lines,columns,img,noms):
        height,width,channels = img.shape
        cut_lines = int(height / lines)
        cut_columns = int(width/columns)
        print("Height:",height," Width:",width)
        print("Dim lines:", cut_lines," Dim col:",cut_columns)
        var = []
        for i in range(8):
            begin = i *cut_lines
            end = cut_lines * (i+1)
            buff = img[begin:end, :(width-40)]
            var.append(buff)
        for i in range(8):
            cv2.imwrite(img_path(noms[i]+'.png'), var[i])
    def cut_images_carac(self):
        list1 = ["Tous types","Monture sans nom","Monture a entrainer","Monture speciale","Vos dragodindes","Monture male","Monture femelle","Monture feconde"]
        list2 = ["Monture non feconde","Monture sterile","Besoin de maturite","Monture fecondee","Serenite positive","Serenite negative","Serenite moyenne","Besoin d'amour"]
        list3 = ["Amour suffisant","Besoin d'endurance","Endurance suffisante","Besoin d'energie","Energie au maximum","Monture venant de naitre","Monture montable","Monture non fatiguee"]
        list4 = ["Besoin d'energie","Energie au maximum","Monture venant de naitre","Monture montable","Monture non fatiguee","Monture 100 fatiguee","Monture moins50 fatiguee","Monture plus50 fatiguee"]
        image1 = cv2.imread(img_path('options1.png'))
        image2 = cv2.imread(img_path('options2.png'))
        image3 = cv2.imread(img_path('options3.png'))
        image4 = cv2.imread(img_path('options4.png'))
        self.cut_images(8,1,image1,list1)
        self.cut_images(8,1,image2,list2)
        self.cut_images(8,1,image3,list3)
        self.cut_images(8,1,image4,list4)
    
    

    """          OBJETS             """
    """ Obtient la photo des objets d'elevage dans l'inventaire"""
    """ L'ordre doit être Foudroyeur, Dragofesse, Baffeur, Caresseur, Mangeoire, Abreuvoir """
    def total_get_objets(self):
        """ OBJETS doivent être placé dans cette ordre dans l'inventaire"""
        list = ["Foudroyeur","Dragofesse","Baffeur","Caresseur","Mangeoire","Abreuvoir"]

        self.get_objects()
        time.sleep(2)
        image1 = cv2.imread(img_path('objects.png'))
        time.sleep(3)
        self.cut_objects(2,5,image1,list)
    def get_objects(self):
        self.key.press('i')
        time.sleep(0.1)
        self.key.release('i')
        time.sleep(2)
        pyautogui.screenshot(img_path("objects.png"),region=self.coord_zones["Zone objets"])
    """ Couple les objets d'elevage de l'inventaire"""
    def cut_objects(self,lines,columns,img,noms):
        height,width,channels = img.shape

        cut_lines = int(height / lines)
        cut_columns = int(width/columns)

        print("Height y:",height," Width x:",width)
        print("Dim lines:", cut_lines," Dim col:",cut_columns)

        vary = []
        #list = ["foudroyeur","dragofesse","baffeur","caresseur","mangeoire","abreuvoir"]
        """for i in range(lines):
            print(i)
            begin_y = i *cut_lines
            end_y = cut_lines * (i+1)
            buff = img[begin_y:end_y,:]
            vary.append(buff)
        for i in range(lines):
            cv2.imwrite(list[i]+'.png', vary[i])"""

        varx = []
        for i in range(lines):
            begin_y = i *cut_lines
            end_y = cut_lines * (i+1)
            buff = img[begin_y:end_y,:]
            for j in range(columns):
                begin_x = j *cut_columns
                end_x = cut_columns * (j+1)
                buff1 = buff[:,begin_x:end_x]
                varx.append(buff1)


        for k in range(len(noms)):
            cv2.imwrite(img_path(noms[k]+'.png'),varx[k])
    

if __name__ == '__main__':


    images = InitImages()
    time.sleep(3)
    #""" Interface Enclos doit être ouvert   """
    images.total_get_carac()

    images.total_get_objets()

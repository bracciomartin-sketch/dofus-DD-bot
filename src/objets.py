import pyautogui
import time
from colorama import init, Fore, Back, Style
from pynput.keyboard import Controller
from coordonnees import Donnees
import pytesseract
import cv2
from paths import img_path

class Objets_Elevage(object):
    def __init__(self):
        print("Init des objets d'élevage.")
        pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files (x86)\Tesseract-OCR\tesseract.exe"
        self.init_coord()
        self.key = Controller()
    """Obtient les coord, zones, objets et options"""
    def init_coord(self):
        coord = Donnees()
        self.coord_screen,self.coord_zones,self.coord_objets,self.coord_options = coord.get_all_coord()

        print("1",self.coord_screen)
        print("2",self.coord_zones)
        print("3",self.coord_objets)
        print("3",self.coord_options)

        self.delay_mach = self.coord_options["Delay mach"]/1000
        self.confi = self.coord_options["Confidence"]/100
        
    "Dépose les items dans l'enclos"  
    def drop_items(self,objet,nombre):
        #Nombre 5 ou 6 
        # 5 Deposer Brak= 
        self.objet = img_path(objet + ".png")
        
        pyautogui.moveTo(self.coord_screen["Barre emotes"])
        pyautogui.click(self.coord_screen["Barre emotes"])
        time.sleep(1)
      
        if nombre == 5:
            order = ["Position 1a","Position 2a","Position 4a","Position 7a","Position 8a"]
            
            for i in range(len(order)):
                    print("1")
                    self.key.press('i')
                    time.sleep(0.1)
                    self.key.release('i')
                    time.sleep(2)
                    time.sleep(self.delay_mach*2)
                    
                    self.state = pyautogui.locateCenterOnScreen(self.objet,region = self.coord_zones["Zone inventaire"],confidence = self.confi)
                    if self.state == None:
                        print("FDF")
                        print(Style.NORMAL + Back.RED + Fore.WHITE + "L'objet" + objet +"n'a pas été trouvé.")
                        time.sleep(0.5)
                    else:
                        print("fdsf")
                        print(Style.NORMAL + Back.GREEN + Fore.WHITE + "L'objet" + objet +"a été trouve dans l'inventaire.")
                        r,s = self.state
                        pyautogui.moveTo(r,s)
                        pyautogui.click(r,s,clicks = 2,interval = 0.1)
                        time.sleep(1.5)

                        pyautogui.moveTo(self.coord_objets[order[i]])
                        pyautogui.click(self.coord_objets[order[i]])
                        time.sleep(self.delay_mach)
        elif nombre == 6:
            order = ["Position 9a","Position 1a","Position 2a","Position 3a","Position 5a","Position 6a","Position 7a","Position 8a"]
            for i in range(len(order)):
                print("1")
                self.key.press('i')
                time.sleep(0.1)
                self.key.release('i')
                time.sleep(self.delay_mach*2)
                if (i == 1) or (i == 7):
                    print("Le coins")
                    self.state = pyautogui.locateCenterOnScreen(img_path("Abreuvoir.png"),confidence = self.confi)
                    if self.state == None:
                        print("FDF")
                        print(Style.NORMAL + Back.RED + Fore.WHITE + "L'objet" + objet +"n'a pas été trouvé.")
                        time.sleep(0.5)
                    else:
                        print("fdsf")
                        print(Style.NORMAL + Back.GREEN + Fore.WHITE + "L'objet" + objet +"a été trouve dans l'inventaire.")
                        r,s = self.state
                        pyautogui.moveTo(r,s)
                        pyautogui.click(r,s,clicks = 2,interval = 0.1)
                        time.sleep(1.5)

                        pyautogui.moveTo(self.coord_objets[order[i]])
                        pyautogui.click(self.coord_objets[order[i]])
                        time.sleep(self.delay_mach) 
                else:
                    print("Le coins")
                    self.state = pyautogui.locateCenterOnScreen(self.objet,confidence = self.confi)
                    if self.state == None:
                        print("FDF")
                        print(Style.NORMAL + Back.RED + Fore.WHITE + "L'objet" + objet +"n'a pas été trouvé.")
                        time.sleep(0.5)
                    else:
                        print("fdsf")
                        print(Style.NORMAL + Back.GREEN + Fore.WHITE + "L'objet" + objet +"a été trouve dans l'inventaire.")
                        r,s = self.state
                        pyautogui.moveTo(r,s)
                        pyautogui.click(r,s,clicks = 2,interval = 0.1)
                        time.sleep(1.5)

                        pyautogui.moveTo(self.coord_objets[order[i]])
                        pyautogui.click(self.coord_objets[order[i]])
                        time.sleep(self.delay_mach)
    """Retire les items de l'enclos"""
    def remove_items(self,nombre):
        if nombre == 5:
            ordre1 = ["Position 8a","Position 7a","Position 4a","Position 2a","Position 1a"]
            ordre2 = ["Position 8b","Position 7b","Position 4b","Position 2b","Position 1b"]
            pyautogui.click(self.coord_screen["Barre emotes"])
            time.sleep(1)
            for i in range(len(ordre1)):
                pyautogui.moveTo(self.coord_objets[ordre1[i]])
                pyautogui.click(self.coord_objets[ordre1[i]])
                time.sleep(self.delay_mach)
                pyautogui.moveTo(self.coord_objets[ordre2[i]])
                pyautogui.click(self.coord_objets[ordre2[i]])
                time.sleep(self.delay_mach)
        elif nombre == 6:
            ordre1 = ["Position 8a","Position 7a","Position 6a","Position 5a","Position 3a","Position 2a","Position 1a", "Position 9a"]
            ordre2 = ["Position 8b","Position 7b","Position 6b","Position 5b","Position 3b","Position 2b","Position 1b", "Position 9b"]
            pyautogui.click(self.coord_screen["Barre emotes"])
            time.sleep(1)
            for i in range(len(ordre1)):
                pyautogui.moveTo(self.coord_objets[ordre1[i]])
                pyautogui.click(self.coord_objets[ordre1[i]])
                time.sleep(self.delay_mach)
                pyautogui.moveTo(self.coord_objets[ordre2[i]])
                pyautogui.click(self.coord_objets[ordre2[i]])
                time.sleep(self.delay_mach)
    
    """Verifie la durabilité des objets"""
    def verify_items(self,nombre):
        # AJOUTER DURABILITE OBJETS
        
        val_max = 18000
        if nombre == 5:
            ordre1 = ["Position 8a","Position 7a","Position 4a","Position 2a","Position 1a"]
            buffer_total = []
            for x in range(len(ordre1)):
                print(f'Objet {x}')
                pyautogui.moveTo(self.coord_objets[ordre1[x]])
                time.sleep(2)
                zone_verif_objets = [730,350,500,150]
                pyautogui.screenshot(img_path("Zone verif objets" + str(x)+".png"),region=zone_verif_objets)
                img = cv2.imread(img_path("Zone verif objets"+str(x)+".png"))
                gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
                thresh = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY | cv2.THRESH_OTSU)[1]
                textos = pytesseract.image_to_string(thresh,  config='digit')
                #textos = pytesseract.image_to_string(thresh,  config='--psm 6 --oem 3 -c tessedit_char_whitelist=/0123456789')

                list_to_pass = "0123456789/"
                begin = 0
                buffer = ""
                pos_slash = 0
                for i in range(len(textos)):
                    if textos[i] in list_to_pass:
                        if begin == 0:
                            begin = i
                        if textos[i] == "/":
                            print(f"Trouvé milieu {i}")
                            pos_slash = len(buffer)
                            print("pos slash",pos_slash)
                            

                        buffer = buffer + textos[i]
                print(f"BUffer {buffer}")      
                val = int(buffer[0:pos_slash])
                total = buffer[pos_slash+1:]
                print(f'value: {val}')
                print("total",total)
                while(val>val_max):
                    print("val est trop grand")
                    buff = str(val)
                    buff = buff[1:]
                    val = int(buff)
                if val == 0:
                    print(f"Il faut changer objet {x}")
                buffer_total.append([val,val_max])
                print(buffer_total)
        elif nombre == 6:
            pass




                
   

    def put_item_inv(self):
        pass

if __name__ == "__main__":


    obj = Objets_Elevage()
    time.sleep(2)

    obj.drop_items("abreuvoir",5)
    """obj.remove_items(5)

    obj.drop_items("Foudroyeur",5)

    obj.verify_items(5)

    obj.remove_items(5)"""
    

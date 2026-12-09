


import pyautogui
import time
import pytesseract
import cv2
import random
from pynput.keyboard import Key, Controller
from colorama import init, Fore, Back, Style
from coordonnees import Donnees
from paths import img_path


class Enclos(object):
    def __init__(self,click,zones,items,options):



        self.hum = 0.3 #s
        self.min_hum = 100 #ms
        self.max_hum = 300 #ms

        self.click_ = click
        self.zones_ = zones
        self.items_ = items
        self.options_ = options
        # Initiation necessaire
        init(autoreset=True)
        pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files (x86)\Tesseract-OCR\tesseract.exe"
        self.key = Controller()
        self.init_options()
        self.init_generation(self.generation)

    def init_options(self):
        
        
        self.objet = self.options_["Objet"]
        self.generation = self.options_["Generation"]
        self.delay_mach = self.options_["Delay mach"]/1000 #secondes
        self.nmb_couples = self.options_["Nmb couples"]
        self.confi = self.options_["Confidence"]/100
        print(self.delay_mach)
        print(self.confi)
  
         
        
    def init_generation(self,generation):
        self.limit = 1000 - (generation * 77) + 70
        print("Limit est de:", self.limit)
        return(self.limit)

    """ Fonction qui permet de creer chaqye combinaison etable et enclos """
    """ Exemple: Besoin d'amour, seren pos et monture male"""
    def options_enclos_etable(self,option1,option2,option3,option_enclos):

        self.option1 = option1
        self.option2 = option2
        self.option3 = option3
        self.option_enclos = option_enclos

        print(Style.NORMAL + Back.WHITE + Fore.CYAN + "Recherche des options pour l'enclos")
        print(Style.NORMAL + Back.WHITE + Fore.CYAN + "     ETABLE: Op1: " + option1 + " | Op2:" + option2 +  " | Op3:" + option3)
        print(Style.NORMAL + Back.WHITE + Fore.CYAN + "     ENCLOS: Op : " + option_enclos)


        self.compt = 0


        """ On ouvre les 3 barres de recherche etable """
        time.sleep(self.hum+(random.randrange(self.min_hum, self.max_hum, 3)/1000))

        pyautogui.click(self.click_["Plus"])
        time.sleep(self.hum+(random.randrange(self.min_hum, self.max_hum, 3)/1000))

        pyautogui.click(self.click_["Plus"])
        time.sleep(self.hum+(random.randrange(self.min_hum, self.max_hum, 3)/1000))


        """ OPTION_1 """

        time.sleep(self.hum+(random.randrange(self.min_hum, self.max_hum, 3)/1000))

        pyautogui.moveTo(self.click_["TT1 etable"])
        pyautogui.click(self.click_["TT1 etable"])
        time.sleep(self.delay_mach)
        self.find_option_click(self.option1,"Zone etable",self.confi)
        time.sleep(1)


        """ OPTION_2 """

        time.sleep(self.hum+(random.randrange(self.min_hum, self.max_hum, 3)/1000))

        pyautogui.moveTo(self.click_["TT2 etable"])
        pyautogui.click(self.click_["TT2 etable"])
        self.find_option_click(self.option2,"Zone etable",self.confi)
        time.sleep(1)

        """ OPTION_3 """


        if option3 =="":
            print("Pas de valeur pour Option3")
        else:
            time.sleep(self.hum+(random.randrange(self.min_hum, self.max_hum, 3)/1000))

            pyautogui.moveTo(self.click_["TT3 etable"])
            pyautogui.click(self.click_["TT3 etable"])
            time.sleep(0.1)
            self.find_option_click(self.option3,"Zone etable",self.confi)

        """ OPTION_ENCLOS"""

        time.sleep(self.hum+(random.randrange(self.min_hum, self.max_hum, 3)/1000))

        pyautogui.click(self.click_["TT enclos"])
        print("CLICK TT enclos")


        self.find_option_click(self.option_enclos,"Zone enclos",self.confi)

        """ Ouvre la porte de l'enclos en fonction de la ville """
    """ Ouvre les portes d'un enclos """
    def ouvr_porte(self):
        time.sleep(2)

        time.sleep(self.hum+(random.randrange(self.min_hum, self.max_hum, 3)/1000))

        pyautogui.click(self.click_["Porte"])
        time.sleep(self.delay_mach*3)

    """ Envoyer toutes les DD d'un endroit vers l'autre """
    def envoyer(self,debut,fin):
        self.debut = debut
        self.fin = fin
        if self.debut == "etable":
            if self.fin == "enclos":
                pyautogui.moveTo(self.click_["Fleche etable"])
                pyautogui.click(self.click_["Fleche etable"])
                time.sleep(self.hum+(random.randrange(self.min_hum, self.max_hum, 3)/1000))

                pyautogui.moveTo(self.click_["Etable - enclos"])
                pyautogui.click(self.click_["Etable - enclos"])
                time.sleep(self.hum+(random.randrange(self.min_hum, self.max_hum, 3)/1000))

            elif(self.fin == "inventaire"):
                pyautogui.moveTo()
                pyautogui.click(self.click_["Fleche etable"])
                time.sleep(self.hum+(random.randrange(self.min_hum, self.max_hum, 3)/1000))

                pyautogui.moveTo()
                pyautogui.click(self.click_["Etable - inventaire"])
                time.sleep(self.hum+(random.randrange(self.min_hum, self.max_hum, 3)/1000))

        elif(self.debut == "enclos"):
            if self.fin == "etable":
                pyautogui.moveTo()
                pyautogui.click(self.click_["Fleche enclos"])
                time.sleep(self.hum+(random.randrange(self.min_hum, self.max_hum, 3)/1000))
                
                pyautogui.moveTo()
                pyautogui.click(self.click_["Enclos - etable"])
                time.sleep(self.hum+(random.randrange(self.min_hum, self.max_hum, 3)/1000))

            elif(self.fin == "inventaire"):
                pyautogui.moveTo()
                pyautogui.click(self.click_["Fleche enclos"])
                time.sleep(self.hum+(random.randrange(self.min_hum, self.max_hum, 3)/1000))

                pyautogui.moveTo()
                pyautogui.click(self.click_["Enclos - inventaire"])
                time.sleep(self.hum+(random.randrange(self.min_hum, self.max_hum, 3)/1000))

        elif(self.debut == "inventaire"):
            if self.fin == "enclos":
                pyautogui.moveTo()
                pyautogui.click(self.click_["Fleche inventaire"])
                time.sleep(self.hum+(random.randrange(self.min_hum, self.max_hum, 3)/1000))

                pyautogui.moveTo()
                pyautogui.click(self.click_["Inventaire - enclos"])
                time.sleep(self.hum+(random.randrange(self.min_hum, self.max_hum, 3)/1000))

            elif(self.fin == "etable"):
                pyautogui.moveTo()
                pyautogui.click(self.click_["Fleche inventaire"])
                time.sleep(self.hum+(random.randrange(self.min_hum, self.max_hum, 3)/1000))

                pyautogui.moveTo()
                pyautogui.click(self.click_["Inventaire - etable"])
                time.sleep(self.hum+(random.randrange(self.min_hum, self.max_hum, 3)/1000))

        else:
            print("Mauvaise données.")
        print(Style.NORMAL + Back.MAGENTA + Fore.WHITE +  self.debut +"=>" + self.fin)
    """ Remets les options a zéro"""
    def reset_options(self):
        time.sleep(self.hum+(random.randrange(self.min_hum, self.max_hum, 3)/1000))

        pyautogui.click(self.click_["Moins"])
        time.sleep(self.hum+(random.randrange(self.min_hum, self.max_hum, 3)/1000))

        pyautogui.click(self.click_["Moins"])
        time.sleep(self.hum+(random.randrange(self.min_hum, self.max_hum, 3)/1000))

        pyautogui.click(self.click_["TT1 etable"])

        time.sleep(self.hum+(random.randrange(self.min_hum, self.max_hum, 3)/1000))


        for i in range(10):
            pyautogui.scroll(200)
        self.compt = 0
        while(1):
            self.state = pyautogui.locateCenterOnScreen(img_path("Tous types.png"),region = self.zones_["Zone etable"],confidence = self.confi)
            if self.state == None:
                if self.compt == 4:
                    pyautogui.scroll(-200)
                    print("Pas trouvé: tous_types.png dans etable")
                    time.sleep(self.hum+(random.randrange(self.min_hum, self.max_hum, 3)/1000))

                    break
                self.compt = self.compt + 1
            else:
                time.sleep(self.hum+(random.randrange(self.min_hum, self.max_hum, 3)/1000))

                #on clique sur tous types
                r,s = self.state
                pyautogui.click(r,s)
                break



        time.sleep(self.hum+(random.randrange(self.min_hum, self.max_hum, 3)/1000))

        pyautogui.click(self.click_["TT enclos"])
        print("CLICK TT enclos")
        time.sleep(self.hum+(random.randrange(self.min_hum, self.max_hum, 3)/1000))


        for i in range(10):
            pyautogui.scroll(200)
        self.compt = 0
        while(1):
            self.state = pyautogui.locateOnScreen(img_path("Tous types.png"),region = self.zones_["Zone enclos"],confidence = self.confi)
            if self.state == None:
                if self.compt == 4:
                    pyautogui.scroll(-200)
                    print("Pas trouvé: tous_types.png dans enclos")
                    break
                self.compt = self.compt + 1
            else:
                time.sleep(self.hum+(random.randrange(self.min_hum, self.max_hum, 3)/1000))

                #on clique sur tous types
                r,s = pyautogui.center(self.state)
                pyautogui.click(r,s)
                print(Style.NORMAL + Back.MAGENTA + Fore.WHITE + "Options remis à zéro")
                break
    """ Utilise les emotes pour faire bouger les DD """
    def emotes(self,rotations):
        pyautogui.click(self.click_["Barre emotes"])
        print(Style.NORMAL + Back.MAGENTA + Fore.WHITE + "Debut de" + str(rotations)  + "rotations d'émotes")

        self.rot = rotations


        for i in range(self.rot): #Rotations de 12s
            print(i)
            self.key.press('!')
            time.sleep(0.1+random.randrange(50, 150, 3)/1000)
            self.key.release('!')
            time.sleep(5+random.randrange(self.min_hum, self.max_hum, 3)/1000)
            self.key.press('ç')
            time.sleep(0.1+random.randrange(50, 150, 3)/1000)
            self.key.release('ç')
            time.sleep(5+random.randrange(self.min_hum, self.max_hum, 3)/1000)

    
    def TestSerenEtable(self,limit,way):
        end_seren_test = False
        bad_img_count = 0
        double = 0
        changement = False
        last_value = 10001
        time.sleep(self.hum+(random.randrange(self.min_hum, self.max_hum, 3)/1000))

        pyautogui.moveTo(self.click_["Etable 1"])
        pyautogui.click(self.click_["Etable 1"])
 
        time.sleep(self.hum+(random.randrange(self.min_hum, self.max_hum, 3)/1000))
        pyautogui.scroll(300)
        time.sleep(self.hum+(random.randrange(self.min_hum, self.max_hum, 3)/1000))
        pyautogui.scroll(300)
        time.sleep(self.hum+(random.randrange(self.min_hum, self.max_hum, 3)/1000))
        pyautogui.scroll(300)

        time.sleep(self.hum+(random.randrange(self.min_hum, self.max_hum, 3)/1000))

        pyautogui.moveTo(self.click_["Etable 1"])
        pyautogui.click(self.click_["Etable 1"])


        while (end_seren_test == False and bad_img_count <4):
            time.sleep(self.delay_mach+(random.randrange(self.min_hum, self.max_hum, 3)/1000))
            pyautogui.screenshot(img_path("Zone chiffre serenite.png"),region=self.zones_["Zone chiffre serenite"])
            img = cv2.imread(img_path("Zone chiffre serenite.png"))
            gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            thresh = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY | cv2.THRESH_OTSU)[1]
            text = pytesseract.image_to_string(thresh, config='--psm 6')
            """buf = ""
            for i in range(len(text)):
                if text[i].isnumeric() == True:
                    buf = buf + text[i]
            print("buf seren",buf)
            text = buf"""
            print(text)
            if limit < 0:
                if text[0].isnumeric() == False:
                    print("wajo",text[0])
                    print(type(text))
                    text = '-' + text[1:]
                    print("gang",text)
            try :
                int_value = int(text)
                
                
            except:
                print(Style.BRIGHT + Back.RED + Fore.WHITE + "On ne sait pas lire la valeur")
                int_value = None
                bad_img_count += 1

            if int_value == None:
                time.sleep(0.1)
                self.key.press(Key.down)
                time.sleep(0.1)
                self.key.release(Key.down)
            elif int_value == last_value:
                double += 1 
                if double > 4:
                    end_seren_test = True
            else:
                if way == "-":
                    #en dessous de la valeur
                    if int_value < limit:
                        #c'est ce qu'on recherche
                        print(Style.BRIGHT + Back.GREEN + Fore.WHITE + "Valeur est En dessous")

                        self.key.press("'")
                        time.sleep(0.1)
                        self.key.release("'")
                        time.sleep(0.2)
                        changement  = True
                    else:
                        self.key.press(Key.down)
                        time.sleep(0.1)
                        self.key.release(Key.down)
                        time.sleep(0.1)
                        print("To high")
                elif way == "+":
                    #au dessus de la valeur
                    if int_value > limit:
                        #c'est ce qu'on veut
                        print(Style.BRIGHT + Back.GREEN + Fore.WHITE + "Valeur est au dessus")
                        self.key.press("'")
                        time.sleep(0.1)
                        self.key.release("'")
                        time.sleep(0.2)
                        changement = True
                        
                    else:
                        self.key.press(Key.down)
                        time.sleep(0.1)
                        self.key.release(Key.down)
                        time.sleep(0.1)
                        print("Trop bas")
                if last_value != int_value :
                    bad_img_count = 0
                last_value = int_value
        return changement

    def fin_etable(self):
        #Option 1 2 3 Encore actif?

        self.test_tt1 = pyautogui.locateOnScreen((img_path(self.option1 + ".png")), region=self.zones_["Zone etable"],confidence = self.confi )
        self.test_tt2 = pyautogui.locateOnScreen((img_path(self.option2 + ".png")), region=self.zones_["Zone etable"],confidence = self.confi )
        self.test_tt3 = pyautogui.locateOnScreen((img_path(self.option3 + ".png")), region=self.zones_["Zone etable"],confidence = self.confi )
        if (self.test_tt1) == None or (self.test_tt2 == None) or (self.test_tt3 == None):
            #les carac on changé donc il n'y en a plus
            self.etat_etable = True #True = FINI False = Pas encore fini
            return True
        else:
            #les carac on pas changé 
            self.dd = pyautogui.locateOnScreen(img_path('DD anonyme.png'), region = self.zones_["Zone etable"],confidence = self.confi )
            if self.dd != None:
                #Il y a encore des DD avec les bonnes caracs
                self.etat_etable = True
                return False
            else:
                self.etat_etable = False
                return True

    def fin_enclos(self):
        pyautogui.moveTo(self.click_["TT enclos"])
        pyautogui.click(self.click_["TT enclos"])
        time.sleep(self.delay_mach+(random.randrange(self.min_hum, self.max_hum, 3)/1000))
        pyautogui.scroll(500)
        time.sleep(self.hum+(random.randrange(self.min_hum, self.max_hum, 3)/1000))
        pyautogui.scroll(500)
        self.state = pyautogui.locateOnScreen(img_path("Tous Types.png"),region = self.zones_["Zone enclos"],confidence = self.confi)

        if self.state != None:
            
            time.sleep(self.hum+(random.randrange(self.min_hum, self.max_hum, 3)/1000))
            time.sleep(self.hum+(random.randrange(self.min_hum, self.max_hum, 3)/1000))

            r,s = pyautogui.center(self.state)
            pyautogui.click(r,s)

            self.dd = pyautogui.locateOnScreen(img_path('DD anonyme.png'), region=self.zones_["Zone enclos"],confidence = self.confi )
            if self.dd != None:
                print(Style.NORMAL + Back.WHITE + Fore.CYAN + "Il y a encore des DD dans [ENCLOS] pas pret avec option " + self.option_enclos )
                time.sleep(self.hum+(random.randrange(self.min_hum, self.max_hum, 3)/1000))
                pyautogui.moveTo(self.click_["TT enclos"])
                pyautogui.click(self.click_["TT enclos"])
                
                self.compt = 0
                while(1):
                    time.sleep(self.delay_mach+(random.randrange(self.min_hum, self.max_hum, 3)/1000))

                    self.state = pyautogui.locateCenterOnScreen(img_path(self.option_enclos + ".png"), region= self.zones_["Zone enclos"], confidence = self.confi)
                    if self.state != None:
                        time.sleep(self.hum+(random.randrange(self.min_hum, self.max_hum, 3)/1000))
                        #r,s = pyautogui.center(self.state)
                        r,s = self.state
                        #clique sur l'ancienne option de lenclos
                        pyautogui.click(r,s)
                        return False
                    else:
                        time.sleep(self.hum+(random.randrange(self.min_hum, self.max_hum, 3)/1000))
                        pyautogui.scroll(-200)

                        if self.compt == 6:
                            print("Pas trouvé:",self.option_enclos,"dans enclos")
                            return False
                        self.compt = self.compt + 1
            else:
                print("Plus de DD dans l'enclos")
                return True


    """ Verifie les limites de la sérénite dans l'enclos. Sortie en fonction des options """
    def cycle_verification(self):
        changement_enclos = False
        self.dd = pyautogui.locateOnScreen(img_path('DD anonyme.png'), region=self.zones_["Zone enclos"],confidence = self.confi )
        if self.dd != None:
            #Il y a des DD dans l'enclos pret
            print("Il y a des DD dans l'enclos.")
            if (self.option_enclos == 'Amour suffisant') or (self.option_enclos == 'Energie au maximum') or (self.option_enclos == 'Monture montable') or (self.option_enclos == 'Endurance suffisante') or (self.option_enclos == "Serenite positive" and self.option3 == "Monture femelle") or (self.option_enclos == "Serenite negative" and self.option3 == "Monture male") :
                self.envoyer("enclos","etable")
                print("uno")
                changement_enclos = True

            elif ((self.option1 == "Serenite negative" or self.option1 == "Serenite positive" ) and self.option2 == "Besoin d'endurance" and self.option3 == "Monture femelle" and self.option_enclos == "Serenite negative"):
                #sérénité POS ou NEG de F qui doit avoir sérénité < -limit a besoin de test le chiffre
                changement_enclos = self.TestSerenEnclos(self.limit*(-1),"-")
                print('due')
                
            elif((self.option1 == "Serenite negative" or self.option1 == "Serenite positive" ) and self.option2 == "Besoin d'amour" and self.option3 == "Monture male" and self.option_enclos == "Serenite positive"):
                #sérénité POS ou NEG de M qui doit avoir sérénité > limit a besoin de test le chiffre
                changement_enclos = self.TestSerenEnclos(self.limit,"+")
                print("trei")
            elif (self.option_enclos == "Serenite moyenne"):
                self.envoyer("enclos","inventaire")
                changement_enclos = True
            
            if changement_enclos == True:
            #Vérifie si il y a encore des DD dans l'enclos
                    etat_etable = self.fin_etable()
                    print("etat etable",etat_etable)
                    if etat_etable == False:
                        self.envoyer("etable","enclos")
                        print("quatro")
                        return False
                    elif etat_etable == True:
                        etat_enclos2 = self.fin_enclos()
                        if (etat_enclos2 == False):
                            #il y a encore des DD dans l'enclos
                            print('cinco')
                            return False
                        elif(etat_enclos2 == True):

                            print(Style.NORMAL + Back.BLUE  + "Option [FINIIIIIIII]" + self.option_enclos )

                            return True
            else:
                    print("Pas eu de changement dans l'enclos")
                    return False   
        else:
                if changement_enclos == True:
                    etat_etable = self.fin_etable()
                    if (etat_etable == False):
                        print("Il y en a encore dans l'etable, on continue")
                        return False
                        #self.envoyer("etable","enclos")
                    elif (etat_etable == True):
                        if (self.fin_enclos() == False):
                            print("Il y a encore des DD dans l'enclos")
                            return False
                        else:
                            print("Il n'y a plus de DD dans l'enclos")
                            return True

                else:
                    print("Rien a changé")
                    return False 
                
        
    def cycle_chiffre_seren_etable(self,limit):
        time.sleep(self.reaction_hum)
        time.sleep(0.1)
        pyautogui.scroll(300)
        time.sleep(0.2)
        pyautogui.moveTo(self.coord_screen["et1"])
        pyautogui.click(self.coord_screen["et1"])

        verif = 0
        skip = 0
        while skip <4:

            time.sleep(self.delay_mach*1.5)
            pyautogui.screenshot(img_path("seren.png"),region=self.coord_zones["zone chiffre serenite"])
            time.sleep(0.1)
            img = cv2.imread(img_path("seren.png"))
            text = pytesseract.image_to_string(img,config='digits')
            print(text)
            try :
                int_value = int(text)
                if verif == int_value:
                    skip +=1
                else:
                    verif = int_value
            except:
                print(Style.BRIGHT + Back.RED + Fore.WHITE + "On ne sait pas lire la valeur")
                int_value = None

            if int_value == None:
                time.sleep(0.1)
                self.key.press(Key.down)
                time.sleep(0.1)
                self.key.release(Key.down)
            else:

                print("gang",int_value)

                test = -1*limit
                print("+ limit",limit)
                print("- limit", test)

                if int_value > limit:
                    print("plus haut que limit",limit)
                    if (self.option1 == "serenite_positive" and self.option2 == "besoin_damour" and self.option3 == "monture_male"):

                        print(Style.BRIGHT + Back.GREEN + Fore.WHITE + "Valeur plus grand" + str(int_value))
                        print("il est bon, envoie vers inventaire")
                        time.sleep(0.2)
                        self.key.press("'")
                        time.sleep(0.1)
                        self.key.release("'")
                    else:
                        print(Style.BRIGHT + Back.RED + Fore.WHITE + "Autres options")
                        self.key.press(Key.down)
                        time.sleep(0.1)
                        self.key.release(Key.down)

                elif int_value < limit:
                    print("plus bas que limit",limit)
                    if int_value < test:
                        print("plus bas que test",test)
                        if (self.option1 == "serenite_negative" and self.option2 == "besoin_dendurance" and self.option3 == "monture_femelle"):
                            print(Style.BRIGHT + Back.GREEN + Fore.WHITE + "Valeur plus petit" + str(int_value))
                            time.sleep(0.2)
                            self.key.press("'")
                            time.sleep(0.1)
                            self.key.release("'")
                        else:
                            print(Style.BRIGHT + Back.RED + Fore.WHITE + "Autres options" + str(int_value))
                            self.key.press(Key.down)
                            time.sleep(0.1)
                            self.key.release(Key.down)
                    else:
                        print("Valuer entre les deux limites: ",str(test)," <->",str(limit))
                        self.key.press(Key.down)
                        time.sleep(0.1)
                        self.key.release(Key.down)
                print("dfqds",test)


        """ Verifie les limites de la sérénite dans l'enclos. Sortie en fonction des options """
    """ Verifie les limites de la sérénite dans l'enclos. Sortie en fonction des options """
    def cycle_chiffre_seren(self,limit):
        verif = 0
        skip = 0
        time.sleep(0.1)

        pyautogui.moveTo(self.coord_screen["enc1"])
        pyautogui.click(self.coord_screen["enc1"])
        time.sleep(0.1)
        pyautogui.scroll(300)
        time.sleep(0.2)
        pyautogui.moveTo(self.coord_screen["enc1"])
        pyautogui.click(self.coord_screen["enc1"])
        time.sleep(0.5)
        prob_count = 0
        changement  = False
        skip = 0
        cant_see_count = 0
        stop = False
        while(skip < 3 and cant_see_count < 3):
            time.sleep(self.delay_mach)
            pyautogui.screenshot(img_path("seren.png"),region=self.coord_zones["zone chiffre serenite"])
            time.sleep(0.1)
            img = cv2.imread(img_path("seren.png"))
            text = pytesseract.image_to_string(img,config='digits')
            print(text)

            try :
                int_value = int(text)
                if verif == int_value:
                    skip +=1
                else:
                    verif = int_value
            except:
                print(Style.BRIGHT + Back.RED + Fore.WHITE + "On ne sait pas lire la valeur")
                int_value = None
                cant_see_count += 1

            if int_value == None:
                time.sleep(0.1)
                self.key.press(Key.down)
                time.sleep(0.1)
                self.key.release(Key.down)
            else:
                test = -1*limit
                print("+ limit",limit)
                print("- limit", test)

                if int_value > limit:
                    time.sleep(0.5)
                    print("plus haut que limit",limit)
                    if (self.option1 == "serenite_positive" and self.option2 == "besoin_damour" and self.option3 == "monture_male" and self.option_enclos == "serenite_positive"):

                        print(Style.BRIGHT + Back.GREEN + Fore.WHITE + "Valeur plus grand" + str(int_value))
                        print("il est bon, envoie vers inventaire")
                        time.sleep(0.2)
                        self.key.press("'")
                        time.sleep(0.1)
                        self.key.release("'")
                        changement = True
                    elif(self.option1 == "serenite_negative" and self.option2 == "besoin_damour" and self.option3 == "monture_male" and self.option_enclos == "serenite_positive"):
                        print(Style.BRIGHT + Back.GREEN + Fore.WHITE + "Valeur plus grand" + str(int_value))
                        print("il est bon, envoie vers inventaire")
                        time.sleep(0.2)
                        self.key.press("'")
                        time.sleep(0.1)
                        self.key.release("'")
                        changement = True
                    else:
                        print(Style.BRIGHT + Back.RED + Fore.WHITE + "Autres options")
                        self.key.press(Key.down)
                        time.sleep(0.1)
                        self.key.release(Key.down)

                elif int_value < limit:
                    print("plus bas que limit",limit)
                    if int_value < test:
                        print("plus bas que test",test)
                        if (self.option1 == "serenite_negative" and self.option2 == "besoin_dendurance" and self.option3 == "monture_femelle" and self.option_enclos == "serenite_negative"):
                            print(Style.BRIGHT + Back.GREEN + Fore.WHITE + "Valeur plus petit" + str(int_value))
                            time.sleep(0.2)
                            self.key.press("'")
                            time.sleep(0.1)
                            self.key.release("'")
                            changement = True
                        elif(self.option1 == "serenite_positive" and self.option2 == "besoin_dendurance" and self.option3 == "monture_femelle" and self.option_enclos == "serenite_negative"):
                            print(Style.BRIGHT + Back.GREEN + Fore.WHITE + "Valeur plus petit" + str(int_value))
                            time.sleep(0.2)
                            self.key.press("'")
                            time.sleep(0.1)
                            self.key.release("'")
                            changement = True
                        else:
                            print(Style.BRIGHT + Back.RED + Fore.WHITE + "Autres options" + str(int_value))
                            self.key.press(Key.down)
                            time.sleep(0.1)
                            self.key.release(Key.down)
                    else:
                        print("Valuer entre les deux limites: ",str(test)," <->",str(limit))
                        self.key.press(Key.down)
                        time.sleep(0.1)
                        self.key.release(Key.down)
        return changement
    def TestSerenEnclos(self,limit,way):
        end_seren_test = False
        bad_img_count = 0
        double = 0
        changement = False
        last_value = 10001
        #limit is an integer neg or pos
        # way is "-" for below
        # way is "+" for up
        pyautogui.moveTo(self.click_["Enclos 1"])
        pyautogui.click(self.click_["Enclos 1"])
        time.sleep(0.1)
        pyautogui.scroll(300)
        time.sleep(0.2)
        pyautogui.moveTo(self.click_["Enclos 1"])
        pyautogui.click(self.click_["Enclos 1"])
        
        
        while(end_seren_test == False and bad_img_count <4):
            time.sleep(self.delay_mach)
            pyautogui.screenshot(img_path("Zone chiffre serenite.png"),region=self.zones_["Zone chiffre serenite"])
            img = cv2.imread(img_path("Zone chiffre serenite.png"))
            gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            thresh = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY | cv2.THRESH_OTSU)[1]
            text = pytesseract.image_to_string(thresh, config='--psm 6')
            try :
                int_value = int(text)
                
            except:
                print(Style.BRIGHT + Back.RED + Fore.WHITE + "On ne sait pas lire la valeur")
                int_value = None
                bad_img_count += 1

            if int_value == None:
                time.sleep(0.1)
                self.key.press(Key.down)
                time.sleep(0.1)
                self.key.release(Key.down)
                

            elif int_value == last_value:
                double += 1 
                if double > 4:
                    end_seren_test = True
            else:
                if way == "-":
                    #en dessous de la valeur
                    if int_value < limit:
                        #c'est ce qu'on recherche
                        self.key.press("'")
                        time.sleep(0.1)
                        self.key.release("'")
                        time.sleep(0.2)
                        changement  = True
                    else:
                        self.key.press(Key.down)
                        time.sleep(0.1)
                        self.key.release(Key.down)
                        time.sleep(0.1)
                        print("To high")
                elif way == "+":
                    #au dessus de la valeur
                    if int_value > limit:
                        #c'est ce qu'on veut
                        
                        self.key.press("'")
                        time.sleep(0.1)
                        self.key.release("'")
                        time.sleep(0.2)
                        changement = True
                        
                    else:
                        
                        self.key.press(Key.down)
                        time.sleep(0.1)
                        self.key.release(Key.down)
                        time.sleep(0.1)
                        print("Trop bas")
                if last_value != int_value :
                    bad_img_count = 0
                last_value = int_value

        return changement
          


    """ Quitte l'interface de l'enclos """
    def quitter_interface(self):
        time.sleep(1)
        pyautogui.click(self.click_["Quitter"])
        print("CLICK quitter")
    """ Cycle pour accoupler des DD fecondes input[rotations: nombre de rotations]"""


    def accouplements(self,rotations):

        pyautogui.moveTo(self.click_["Plus"])
        pyautogui.click(self.click_["Plus"])
        print("1")
        time.sleep(self.hum+(random.randrange(self.min_hum, self.max_hum, 3)/1000))

        pyautogui.moveTo(self.click_["Plus"])
        pyautogui.click(self.click_["Plus"])
        print("2")
        time.sleep(self.hum+(random.randrange(self.min_hum, self.max_hum, 3)/1000))

        pyautogui.moveTo(self.click_["TT1 etable"])
        pyautogui.click(self.click_["TT1 etable"])
        print("3")
        time.sleep(1)
        self.find_option_click("Monture male","Zone etable",self.confi)
        time.sleep(self.delay_mach)
        pyautogui.moveTo(self.click_["TT2 etable"])
        pyautogui.click(self.click_["TT2 etable"])
        print("4")
        self.find_option_click("Monture feconde","Zone etable",self.confi)
        type_change = "Monture femelle"
        for x in range(rotations):

            time.sleep(1.5)
            pyautogui.moveTo(self.click_["Etable 1"])
            pyautogui.click(self.click_["Etable 1"])
            time.sleep(2)
            for i in range(5):

                self.key.press('é')
                time.sleep(0.1)
                self.key.release('é')
                time.sleep(2)

            time.sleep(1)
            pyautogui.moveTo(self.click_["TT1 etable"])
            pyautogui.click(self.click_["TT1 etable"])
            self.find_option_click(type_change,"Zone etable",self.confi)
            time.sleep(self.hum+(random.randrange(self.min_hum, self.max_hum, 3)/1000))

            self.envoyer("etable","enclos")

            self.emotes(2)

            time.sleep(1)
            self.envoyer("enclos","etable")

            if type_change == "Monture femelle":
                type_change = "Monture male"
            elif type_change == "Monture male":
                type_change = "Monture femelle"
    def verif_fatigue(self):
        pass
    """" Fonction qui permet de trouver une image dans une certaine zone """

    def find_option(self,image_name,zone,confidence):
        image_name = img_path(image_name + ".png")
        
        #Remonte les liste au cas ou on est tout en bas
        pyautogui.scroll(300)
        time.sleep(0.1)
        pyautogui.scroll(300)
        time.sleep(0.1)
        pyautogui.scroll(300)
        time.sleep(0.1)
        pyautogui.scroll(300)
        time.sleep(0.3)




        for i in range(4):
            coord = pyautogui.locateCenterOnScreen(image_name, region = self.zones_[zone], confidence = confidence)
            if coord != None:
                return(coord)
            else:
                time.sleep(0.2)
                pyautogui.scroll(-200)
                time.sleep(0.1)
                pyautogui.scroll(-200)
                time.sleep(0.2)
        return(False)
                

    def find_option_click(self,image_name,zone,confidence):
        coord = self.find_option(image_name,zone,confidence)
        if coord != False:
            pyautogui.moveTo(coord)
            pyautogui.click(coord)
    def find_image(self,image,zone,confidence):
        image = img_path(image + ".png")
        time.sleep(self.hum+(random.randrange(self.min_hum, self.max_hum, 3)/1000))

        print(self.zones_[zone])
        count = 0
        self.state = None
        pyautogui.scroll(300)
        time.sleep(0.1)
        pyautogui.scroll(300)
        time.sleep(0.1)
        pyautogui.scroll(300)
        time.sleep(0.3)
        print("hey")
        while(True):
            print("hey2")

            coord = pyautogui.locateCenterOnScreen(image, region = self.zones_[zone], confidence = confidence)
            #coord = pyautogui.locateCenterOnScreen(image, region = self.click_[zone],confidence = self.confi)
            print(coord)
            time.sleep(0.2)
            if coord != None :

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
    """" Fonction qui permet de trouver une image dans une certaine zone et cliquer dans le centre"""
    def find_image_click(self,image,zone,confidence):
        etat,coord = self.find_image(image,zone,confidence)
        if etat == True:
            x,y = coord
            time.sleep(0.5)
            pyautogui.moveTo(x,y)
            pyautogui.click(x,y)
        else:
            print("Pas trouvé l'image")

    def tst_image(self):
        pyautogui.moveTo(self.click_["Enclos 1"])
        pyautogui.click(self.click_["Enclos 1"])
        time.sleep(self.delay_mach+(random.randrange(self.min_hum, self.max_hum, 3)/1000))
        pyautogui.screenshot(img_path("Zone chiffre serenite.png"),region=self.zones_["Zone chiffre serenite"])
        img = cv2.imread(img_path("Zone chiffre serenite.png"))
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        thresh = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY | cv2.THRESH_OTSU)[1]
        thresh = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY | cv2.THRESH_OTSU)[1]
        text = pytesseract.image_to_string(thresh,config='digits')
        #text = pytesseract.image_to_string(thresh, config='--psm 6')
        return text

    def test(self):
        """zone = "Zone etable"
        image = img_path("serenite_positive.png")
        confidence = 0.8
        time.sleep(1)
        pyautogui.moveTo(self.click_["TT1 etable"])
        pyautogui.click(self.click_["TT1 etable"])
        time.sleep(2)
        coord = pyautogui.locateCenterOnScreen(image, region = self.zones_[zone], confidence = confidence)
        print(coord)"""

        time.sleep(self.hum+(random.randrange(self.min_hum, self.max_hum, 3)/1000))

        pyautogui.click(self.click_["TT1 etable"])
        time.sleep(self.delay_mach)
        self.find_option_click("Serenite positive","Zone etable",self.confi)
        time.sleep(1)
        pyautogui.click(self.click_["TT2 etable"])
        time.sleep(self.delay_mach)
        self.find_option_click("Besoin d'endurance","Zone etable",self.confi)

    def loop_complet(self):
        while(1):
            time.sleep(1)
            if self.options_["Emotes"] == 1:
                self.emotes(5)
                time.sleep(1)
            else:
                time.sleep(3)
            
            
            etat = self.cycle_verification()
            time.sleep(1)
            if (etat == True):#il y a plus de DD
                break
        
        
        

if __name__ == "__main__":
    coord = Donnees()
    click, zones, objets, profile = coord.get_all_coord()
    print(profile)
    enc = Enclos(click,zones,objets,profile)
    time.sleep(2)
    #enc.options_enclos_etable("Serenite negative","Besoin d'endurance","Monture femelle","Serenite positive")
    #enc.envoyer('etable',"enclos")
    #enc.TestSerenEtable(-300,'-')
    enc.options_enclos_etable("Serenite negative","Besoin d'amour","Monture male","Serenite positive")

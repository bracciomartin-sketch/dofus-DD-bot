import pyautogui, sys
import random
import time
from pynput.keyboard import Key, Controller
from colorama import init, Fore, Back, Style
from enclos import Enclos
from datetime import datetime
from coordonnees import Donnees
from objets import Objets_Elevage
from colorama import init, Fore, Back, Style

class CyclesDD():
    def __init__(self,click,zones,items,options) -> None:
        self.click_ = click
        self.zones_ = zones
        self.items_ = items
        self.options_ = options
        self.nmb_objets = self.options_["Nmb objets"]
        self.emotes = self.options_["Emotes"]

        self.init_ddlvl()
        
        pass
    def init_ddlvl(self):
        self.enc = Enclos(self.click_,self.zones_,self.items_,self.options_)
        self.obj = Objets_Elevage()
        
    """Monter la sérénité des DD M pour pouvoir Up l'amour après"""
    def etape1(self):

        


        print("Etape 1")
        #self.obj.drop_items("Caresseur",self.nmb_objets)
        #self.UP_SERENITE_MALE("amour")
        self.enc.quitter_interface()
        self.obj.remove_items(self.nmb_objets)
        pass
    """Descendre la serenite des DD F pour pouvoir Up l'endurance après"""
    def etape2(self):
        #self.obj.drop_items("Baffeur",self.nmb_objets)
        self.DOWN_SERENITE_FEMELLE("endurance")
        self.enc.quitter_interface()
        self.obj.remove_items(self.nmb_objets)
    """Up l'amour des DD M"""
    def etape3(self):
        self.obj.drop_items("Dragofesse",self.nmb_objets)
        self.UP_AMOUR("Monture male")
        self.obj.remove_items(self.nmb_objets)
    """Up l'endurance des DD F"""
    def etape4(self):
        self.obj.drop_items("Foudroyeur",self.nmb_objets)
        self.UP_AMOUR("Monture femelle")
        self.obj.remove_items(self.nmb_objets)
        pass

    def etape5(self):
        print("Descends la DD M vers la maturité")
        self.obj.drop_items("Baffeur",self.nmb_objets)
        self.DOWN_SERENITE_MALE('maturite')
        self.obj.remove_items(self.nmb_objets)
    """ Monter la DD F vers la maturité """
    def etape6(self):
        #self.enc.options_enclos_etable("Serenite moyenne","Monture femelle","Besoin de maturite","Serenite moyenne")
        #self.enc.envoyer('etable','inventaire')
        
        #self.enc.reset_options()
        self.obj.drop_items("Caresseur",self.nmb_objets)
        self.UP_SERENITE_FEMELLE("maturite")
        self.obj.remove_items(self.nmb_objets)
        pass
    """ UP MATURITE"""
    def etape7(self):
        #self.obj.drop_items("Abreuvoir",self.nmb_objets)
        self.UP_MATURITE("monture male")
        #self.obj.remove_items(self.nmb_objets)
        pass
    """ Up la maturite des femelles"""
    def etape8(self):
        #self.obj.drop_items("Abreuvoir",self.nmb_objets)
        self.UP_MATURITE("monture femelle")
        self.obj.remove_items(self.nmb_objets)

    def etape9(self):
        self.obj.drop_items("Mangeoire",self.nmb_objets)
        self.UP_ENERGIE("monture male")
        self.obj.remove_items(self.nmb_objets)

    def etape10(self):
        #self.obj.drop_items("Mangeoire",self.nmb_objets)
        self.UP_ENERGIE("monture femelle")
        self.obj.remove_items(self.nmb_objets)
    """ Descendre la serenite des DD M pour up endurance après """
    def etape11(self):
        self.obj.drop_items("Baffeur",self.nmb_objets)
        self.DOWN_SERENITE_MALE("endurance")
        self.obj.remove_items(self.nmb_objets)
    """ Monter la sérénité des DD F pour up amour après"""
    def etape12(self):
        self.obj.drop_items("Caresseur",self.nmb_objets)
        self.UP_SERENITE_FEMELLE("amour")
        self.obj.remove_items(self.nmb_objets)
        pass 


    def UP_MATURITE(self,sexe):


        self.enc.ouvr_porte()
        self.enc.reset_options()
        print(Style.BRIGHT + Back.WHITE + Fore.RED + "---------- UP MATURITE ----------")
        self.enc.options_enclos_etable("Serenite moyenne","Besoin de maturite",sexe,"Monture montable")
        time.sleep(1)
        self.enc.envoyer("etable","enclos")
        time.sleep(1)
        while(1):
            time.sleep(1)
            print('emote',self.emotes)
            if self.emotes == 1:
                self.enc.emotes(5)
                time.sleep(2)
                self.enc.quitter_interface()
                time.sleep(1)
                self.enc.ouvr_porte()
                time.sleep(2)
            else: 
                time.sleep(125+random.randrange(10, 50, 3))
                time.sleep(1+random.randrange(10, 50, 1)/10)
                self.enc.quitter_interface()
                time.sleep(1)
                self.enc.ouvr_porte()
            
            etat = self.enc.cycle_verification()
            time.sleep(1)
            if (etat == True):#il y a plus de DD
                print("Sort de la fonction UP MATURITE")
                return
    """ Monte l'amour """
    def UP_AMOUR(self,sexe): #sexe = "monutre_male" ou "monture_femelle"
        self.enc.ouvr_porte()
        self.enc.reset_options()

        print(Style.BRIGHT + Back.WHITE + Fore.RED +"---------- UP AMOUR ----------")
        self.enc.options_enclos_etable("Serenite positive","Besoin d'amour",sexe,"Amour suffisant")
        time.sleep(1)
        self.enc.envoyer("etable","enclos")
        time.sleep(1)
        while(1):
            time.sleep(1)
            self.enc.emotes(5)
            time.sleep(1)
            etat = self.enc.cycle_verification()
            time.sleep(1)
            if (etat == True):#il y a plus de DD
                print(Style.NORMAL + Back.BLUE  + "Option [FINIIIIIIII]")

                break
        print("Sort de la fonction UP AMOUR")
    """ Monte l'endurance """
    def UP_ENDURANCE(self,sexe): #seren neg/ besoin d'amour/
        self.enc.ouvr_porte()
        self.enc.reset_options()
        print(Style.BRIGHT + Back.WHITE + Fore.RED +"---------- UP ENDURANCE - ---------")
        self.enc.options_enclos_etable("Serenite negative","Besoin d'endurance",sexe,"Endurance suffisante")
        time.sleep(1)
        self.enc.envoyer("etable","enclos")
        time.sleep(1)
        while(1):
            time.sleep(1)
            #self.enc.emotes(5)
            time.sleep(1)
            etat = self.enc.cycle_verification()
            time.sleep(1)
            if (etat == True):#il y a plus de DD
                self.enc.quitter_interface()
                break

        print("Sort de la fonction UP ENDURANCE")
    """ Monte la sérénité de M.     [seren-,bamour,male,positif] =>   On verif la sérénité
                                    [seren+,bamour,male,positif]"""
    def UP_SERENITE_MALE(self,final):       #final = "maturite","amour"
        self.enc.ouvr_porte()
        print("55")
        self.enc.reset_options()
        print("66")
        self.final = final
        print(Style.BRIGHT + Back.WHITE + Fore.RED +"---------- UP SERENITE MALE",self.final," ----------")
        if (self.final == "maturite"):

            self.enc.options_enclos_etable("Serenite negative","Besoin de maturite","Monture male","Serenite positive")
            time.sleep(1)
            self.enc.envoyer("etable","enclos")
            time.sleep(1)
            while(1):
                time.sleep(1)
                self.enc.emotes(2)
                time.sleep(1)
                etat = self.enc.cycle_verification()
                time.sleep(1)
                if (etat == True):#il y a plus de DD
                    break

        elif(self.final == "amour"):
            print("Up serenite male vers amour")
            self.enc.options_enclos_etable("Serenite negative","Besoin d'amour","Monture male","Serenite positive")
            time.sleep(1)
            self.enc.envoyer("etable","enclos")
            time.sleep(1)
            self.enc.loop_complet()

        elif(self.final == "amour-pos"):
            self.enc.options_enclos_etable("Serenite positive","Besoin d'amour","Monture male","Serenite positive")
            time.sleep(1)

            self.enc.envoyer("etable","enclos")
            time.sleep(1)
            while(1):
                time.sleep(1)
                self.enc.emotes(2)
                time.sleep(1)
                etat = self.enc.cycle_verification()
                time.sleep(1)
                if (etat == True):#il y a plus de DD
                    self.enc.envoyer("inventaire","etable")
                    break

        else:
            print(self.final,"n'est pas un bon argument pour la fonction UP SERENITE MALE.")
    """ Monte la séténité de F """
    def UP_SERENITE_FEMELLE(self,final):    #final = "maturite","amour"
        self.enc.ouvr_porte()
        self.enc.reset_options()
        self.final = final
        print(Style.BRIGHT + Back.WHITE + Fore.RED +"---------- UP SERENITE FEMELLE",self.final," ----------")
        if (self.final == "amour"):
            self.enc.options_enclos_etable("Serenite negative","Besoin d'amour","Monture femelle","Serenite positive")
            time.sleep(1)
            self.enc.envoyer("etable","enclos")
            time.sleep(1)
            self.enc.loop_complet()

            

        elif(self.final == "maturite"):
            self.enc.options_enclos_etable("Serenite negative","Besoin de maturite","Monture femelle","Serenite moyenne")
            time.sleep(1)
            self.enc.envoyer("etable","enclos")
            time.sleep(1)
            self.enc.loop_complet()
            self.enc.envoyer("inventaire","etable")



        else:
                print(self.final,"n'est pas un bon argument pour la fonction UP SERENITE FEMELLE.")
    """ Descend la sérénité M """
    def DOWN_SERENITE_MALE(self,final):     #final = "maturite","endurance"
        compt = 0
        self.enc.ouvr_porte()
        self.enc.reset_options()
        self.final = final
        print(Style.BRIGHT + Back.WHITE + Fore.RED +"---------- DOWN SERENITE MALE",self.final," ----------")
        if (self.final == "endurance"):
            self.enc.options_enclos_etable("Serenite positive","Besoin d'endurance","Monture male","Serenite negative")
            time.sleep(1)
            self.enc.envoyer("etable","enclos")
            time.sleep(1)
            self.enc.loop_complet()
          

        elif(self.final == "maturite"):
            self.enc.options_enclos_etable("Serenite positive","Besoin de maturite","Monture male","Serenite moyenne")
            time.sleep(1)
            self.enc.envoyer("etable","enclos")
            time.sleep(1)
            """ LOOP INFINIE """
            self.enc.loop_complet()
            print("FINI GANGSTER? FREE KAMAS")
            


        else:
                print(self.final,"n'est pas un bon argument pour la fonction UP SERENITE FEMELLE.")
    """ Descend la sérénité F   [sen+,bendurance,femelle,negatif] => On verif la sérénité
                                [sen-,bendurance,femelle,negatif]"""
    def DOWN_SERENITE_FEMELLE(self,final):  #final = "maturite","endurance"
        self.enc.ouvr_porte()
        self.enc.reset_options()
        self.final = final
        print(Style.BRIGHT + Back.WHITE + Fore.RED +"---------- DOWN SERENITE FEMELLE",self.final," ----------")
        if (self.final == "endurance"):
            self.enc.options_enclos_etable("Serenite positive","Besoin d'endurance","Monture femelle","Serenite negative")
            time.sleep(1)
            self.enc.envoyer("etable","enclos")
            time.sleep(1)
            self.enc.loop_complet()

        elif(self.final == "maturite"):
            self.enc.options_enclos_etable("Serenite positive","Besoin de maturite","Monture femelle","Serenite negative")
            time.sleep(1)
            self.enc.envoyer("etable","enclos")
            time.sleep(1)
            while(1):
                time.sleep(1)
                self.enc.emotes(2)
                time.sleep(1)
                etat = self.enc.cycle_verification()
                time.sleep(1)
                if (etat == True):#il y a plus de DD
                    break

        elif (self.final == "endurance-neg"):
            self.enc.options_enclos_etable("Serenite negative","Besoin d'endurance","Monture femelle","Serenite negative")
            time.sleep(1)

            self.enc.envoyer("etable","enclos")
            time.sleep(1)
            while(1):
                time.sleep(1)
                self.enc.emotes(2)
                time.sleep(1)
                etat = self.enc.cycle_verification()
                time.sleep(1)
                if (etat == True):#il y a plus de DD
                    self.enc.envoyer('inventaire','etable')
                    break

        else:
                print(self.final,"n'est pas un bon argument pour la fonction UP SERENITE FEMELLE.")

        pass
    """ACCOUPLE LES DD. Pour 125 couples nombre devrait être egal a 30 minimum pour être certain"""
    def ACCOUPLEMENT(self,nombre):
        self.enc.ouvr_porte()
        #self.ville = ville
        #self.obj.drop_items("foudroyeur",self.ville)
        #self.enc.ouvr_porte("brakmar")
        self.enc.accouplements(nombre)
    """ Monte l'energie des DD """
    def UP_ENERGIE(self,sexe):
        self.sexe = sexe
        self.enc.ouvr_porte()
        self.enc.reset_options()
        print(Style.BRIGHT + Back.WHITE + Fore.RED +"---------- UP ENERGIE MALE",self.sexe," ----------")
        self.enc.options_enclos_etable("Monture montable","Besoin d'energie",sexe,"Energie au maximum")
        time.sleep(1)
        self.enc.envoyer("etable","enclos")
        time.sleep(1)
        self.enc.loop_complet()
        self.enc.quitter_interface()
        
        print("Sort de la fonction UP AMOUR")



        pass
    """ Verifie si des DD sont fatigués"""
    def DD_FATIGUE(self):
        pass

if __name__ == "__main__":

    data = Donnees()
    
    coord,zones,objets,options = data.get_all_coord()
    DD = CyclesDD(coord,zones,objets,options)
    #DD.DOWN_SERENITE_MALE("endurance")
    #DD.UP_SERENITE_FEMELLE('amour')
    #DD.UP_ENDURANCE('Monture male')
    #DD.UP_AMOUR('Monture femelle')
    #DD.ACCOUPLEMENT(25)
    DD.etape1()
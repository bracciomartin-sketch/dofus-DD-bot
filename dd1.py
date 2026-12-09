import pyautogui, sys
import time
from pynput.keyboard import Key, Controller
from colorama import init, Fore, Back, Style
from enclos import Enclos
from datetime import datetime
from coordonnees import Donnees
#from objets import Objets_Elevage
from colorama import init, Fore, Back, Style

class DDCycles():
    def __init__(self,click,zones,items,options) -> None:
        self.click_ = click
        self.zones_ = zones
        self.items_ = items
        self.options_ = options
        self.init_ddlvl()
        pass
    def init_ddlvl(self):
        self.enc = Enclos(self.click_,self.zones_,self.items_,self.options_)

        pass


    def UP_MATURITE(self,sexe):

        self.enc.ouvr_porte()
        self.enc.reset_options()
        print(Style.BRIGHT + Back.WHITE + Fore.RED + "---------- UP MATURITE ----------")
        self.enc.options_enclos_etable("serenite_moyenne","besoin_de_maturite",sexe,"monture_montable")
        time.sleep(1)
        self.enc.envoyer("etable","enclos")
        time.sleep(1)
        while(1):
            time.sleep(1)
            self.enc.emotes(5)
            time.sleep(1)
            self.enc.quitter_interface()
            time.sleep(2)
            self.enc.ouvr_porte()
            time.sleep(3)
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
        self.enc.options_enclos_etable("serenite_positive","besoin_damour",sexe,"amour_suffisant")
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
        self.enc.options_enclos_etable("serenite_negative","besoin_dendurance",sexe,"endurance_suffisant")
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

            self.enc.options_enclos_etable("serenite_negative","besoin_de_maturite","monture_male","serenite_positive")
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
            self.enc.options_enclos_etable("serenite_negative","besoin_damour","monture_male","serenite_positive")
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

        elif(self.final == "amour-pos"):
            self.enc.options_enclos_etable("serenite_positive","besoin_damour","monture_male","serenite_positive")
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
            self.enc.options_enclos_etable("serenite_negative","besoin_damour","monture_femelle","serenite_positive")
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

        elif(self.final == "maturite"):
            self.enc.options_enclos_etable("serenite_negative","besoin_de_maturite","monture_femelle","serenite_moyenne")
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
            self.enc.options_enclos_etable("serenite_positive","besoin_dendurance","monture_male","serenite_negative")
            time.sleep(1)
            self.enc.envoyer("etable","enclos")
            time.sleep(1)
            while(1):
                compt += 1
                time.sleep(1)
                self.enc.emotes(3)
                time.sleep(1)
                etat = self.enc.cycle_verification()
                time.sleep(1)
                print("compteur tours: ", compt)
                if (etat == True):#il y a plus de DD
                    break

        elif(self.final == "maturite"):
            self.enc.options_enclos_etable("serenite_positive","besoin_de_maturite","monture_male","serenite_moyenne")
            time.sleep(1)
            self.enc.envoyer("etable","enclos")
            time.sleep(1)
            while(1):
                time.sleep(1)
                self.enc.emotes(3)
                time.sleep(1)
                etat = self.enc.cycle_verification()
                time.sleep(1)
                if (etat == True):#il y a plus de DD
                    break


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
            self.enc.options_enclos_etable("serenite_positive","besoin_dendurance","monture_femelle","serenite_negative")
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

        elif(self.final == "maturite"):
            self.enc.options_enclos_etable("serenite_positive","besoin_de_maturite","monture_femelle","serenite_negative")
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
            self.enc.options_enclos_etable("serenite_negative","besoin_dendurance","monture_femelle","serenite_negative")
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
        self.enc.options_enclos_etable("monture_montable","besoin_denergie",sexe,"energie_au_maximum")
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
                break
        print("Sort de la fonction UP AMOUR")



        pass
    """ Verifie si des DD sont fatigués"""
    def DD_FATIGUE(self):
        pass

if __name__ == "__main__":
    data = Donnees()
    coord,zones,objets,options = data.get_all_coord()
    DD = DDlvl1(coord,zones,objets,options)
    DD.DOWN_SERENITE_MALE("endurance")
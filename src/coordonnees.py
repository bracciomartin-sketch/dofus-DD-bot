import pyautogui
import time
from paths import cfg_path


class Donnees():
    def __init__(self) -> None:
        print("Initiation d'une instance de données.")

    def get_all_coord(self):
        coordonnees = self.get_txt_data("coord.txt","all")
        zones = self.get_txt_data("zones.txt","all")
        items = self.get_txt_data("objets.txt","all")
        options = self.get_txt_data("options.txt","all")
        return(coordonnees,zones,items,options)

    def get_txt_data(self,txtfile,data_wanted):
        with open(cfg_path(txtfile), 'r') as f:
            lines = f.readlines()
        if data_wanted == "all":
            data = {}
            for i in range(len(lines)):
                word = False
                x = False
                y = False     
                count = 0
                while(word == False):
                    if lines[i][count] == ":":

                        word = lines[i][0:count]
                    else:
                        count += 1

                count += 1
                begin = count
                if txtfile == "options.txt":
                   while(x == False):
                    chiffre = lines[i][count]
                    if chiffre == "\n":
                        x = lines[i][begin:count]                       
                    else:
                        count += 1
                    if i > 0:
                        data[word] = int(x)
                    else:
                        data[word] = x
                else:
                    while(x == False):
                        chiffre = lines[i][count]
                        if chiffre == ",":
                            x = lines[i][begin:count]
                        else:
                            count += 1

                    count += 1
                    begin = count
                    if txtfile == "zones.txt":
                        width = False
                        height = False
                        while(y == False):
                            chiffre = lines[i][count]
                            if chiffre == ",":
                                y = lines[i][begin:count]
                            else:
                                count += 1
                        count += 1
                        begin = count
                        while(width == False):
                            chiffre = lines[i][count]
                            if chiffre == ",":
                                width = lines[i][begin:count]
                            else:
                                count += 1

                        count += 1
                        begin = count
                        while(height == False):
                            chiffre = lines[i][count]
                            if chiffre == "\n":
                                height = lines[i][begin:count]
                            else:
                                count += 1
                        data[word] = [int(x),int(y),int(width),int(height)]
                      
                    elif ((txtfile == "coord.txt") or (txtfile == "objets.txt")):
                        while(y == False):
                            chiffre = lines[i][count]
                            if chiffre == "\n":
                                y = lines[i][begin:count]
                            else:
                                count += 1
                        data[word] = [int(x),int(y)]
                    elif (txtfile == "options.txt"):
                        pass
        else:
            list_coord = ["Plus","Moins","TT1 etable","TT2 etable","TT3 etable","TT enclos","Fleche etable",
            "Etable - enclos","Etable - inventaire","Fleche enclos","Enclos - etable","Enclos - inventaire","Fleche inventaire","Inventaire - etable",
            "Inventaire - enclos","Quitter","Porte","Etable 1","Enclos 1","Barre emotes","Icone consommables"]
            list_objets = ["Position 1a","Position 1b","Position 2a","Position 2b","Position 3a","Position 3b","Position 4a","Position 4b","Position 5a","Position 5b","Position 6a","Position 6b","Position 7a","Position 7b","Position 8a","Position 8b","Position 9a","Position 9b","Position 10a","Position 10b"]
            list_zones = ["Zone etable","Zone DD Anonyme","Zone enclos","Zone options","Zone chiffre serenite","Zone objets","Zone inventaire"]
            list_options = ["Enclos","Objet","Nmb objets","Generation","Delay mach","Nmb couples","Confidence","Emotes"]
            len_data = len(data_wanted)
            if ((data_wanted in list_coord) or (data_wanted in list_objets) or (data_wanted in list_zones) or (data_wanted in list_options)):
                bon = False
                x = False
                y = False
                for i in range(len(lines)):
                    if bon == True:
                        break
                    for j in range(len_data):
                        if data_wanted[j] == lines[i][j]:
                            pass
                        else:
                            break
                        if j+1 == len_data:
                            good_line = i
                            word = lines[i][0:j+1]
                            bon = True
                    
                begin = len_data+1
                count = begin
                if (txtfile == "options.txt"):
                    while(x == False):
                        chiffre = lines[good_line][count]
                        if chiffre == "\n":
                            x = lines[good_line][begin:count]
                        else:
                            count += 1
                    return(x)
                else:
                    while(x == False):
                        chiffre = lines[good_line][count]
                        if chiffre == ",":
                            x = lines[good_line][begin:count]
                        else:
                            count += 1

                    count += 1
                    begin = count

                    if txtfile == "zones.txt":
                        width = False
                        height = False
                        while(y == False):
                            chiffre = lines[good_line][count]
                            if chiffre == ",":
                                y = lines[good_line][begin:count]
                            else:
                                count += 1 
                        count += 1
                        begin = count
                        while(width == False):
                            chiffre = lines[good_line][count]
                            if chiffre == ",":
                                width = lines[good_line][begin:count]
                            else:
                                count += 1

                        count += 1
                        begin = count
                        while(height == False):
                            chiffre = lines[good_line][count]
                            if chiffre == "\n":
                                height = lines[good_line][begin:count]
                            else:
                                count += 1
                        data = [int(x),int(y),int(width),int(height)]
                        return(data)
                    elif ((txtfile == "coord.txt") or (txtfile == "objets.txt")):
                        while(y == False):
                            chiffre = lines[good_line][count]
                            if chiffre == "\n":
                                y = lines[good_line][begin:count]
                            else:
                                count += 1
                        data = [int(x),int(y)]
                        return(data)
                        
                    else:
                        print("what?")
                        
            else:
                print("Wrong argument??")
                data = False
        return(data)    
    def save_txt_data(self,txtfile,name,data_stored):
        save = False
        list_str = []
        bon = False
         
        if name == "all":
            if txtfile == "coord.txt":
                
                list_coord = ["Plus","Moins","TT1 etable","TT2 etable","TT3 etable","TT enclos","Fleche etable",
                "Etable - enclos","Etable - inventaire","Fleche enclos","Enclos - etable","Enclos - inventaire","Fleche inventaire","Inventaire - etable",
                "Inventaire - enclos","Quitter","Porte","Etable 1","Enclos 1","Barre emotes","Icone consommables"]
                print(len(list_coord)) 
                if len(list_coord) != len(data_stored):
                    print("Not same amount of data")
                else:
                    save = True
                    for i in range(len(data_stored)):
                        list_str.append(list_coord[i]+":" + str(data_stored[i][0]) +"," + str(data_stored[i][1])) 
            elif txtfile == "zones.txt":             
                list_zones = ["Zone etable","Zone DD Anonyme","Zone enclos","Zone options","Zone chiffre serenite","Zone objets","Zone inventaire"]
                if len(list_zones) != len(data_stored):
                    print("Not same amount of data")
                else:
                    save = True
                    for i in range(len(data_stored)):
                        
                        list_str.append(list_zones[i]+":" + str(data_stored[i][0]) +"," + str(data_stored[i][1]) + "," + str(data_stored[i][2]) + "," + str(data_stored[i][3]))            
            elif txtfile == "objets.txt":
                list_objets = ["Position 1a","Position 1b","Position 2a","Position 2b","Position 3a","Position 3b","Position 4a","Position 4b","Position 5a","Position 5b","Position 6a","Position 6b","Position 7a","Position 7b","Position 8a","Position 8b","Position 9a","Position 9b"]
                if len(list_objets) != len(data_stored):
                    print("Not same amount of data")
                else:
                    save = True
                    for i in range(len(data_stored)):
                        list_str.append(list_objets[i]+":" + str(data_stored[i][0]) +"," + str(data_stored[i][1])) 
              
            elif txtfile == "options.txt":
                list_options = ["Enclos","Objet","Nmb objets","Generation","Delay mach","Nmb couples","Confidence","Emotes"]
                if len(list_options) != len(data_stored):
                    print("Not same amount of data")
                else:
                    save = True
                    for i in range(len(data_stored)):
                        
                        list_str.append(list_options[i]+":" + str(data_stored[i])) 
                
            else:
                print("Wrong file destination")
            if save == True:
                with open(cfg_path(txtfile), 'w') as f:
                    for j in range(len(list_str)):
                            f.write(list_str[j])
                            f.write("\n")
                    print(f"Saving {txtfile} is done. Result {list_str}") 
                    print(f'Length of data: {len(list_str)}')
                    print("") 
        
        else:
            with open(cfg_path(txtfile), 'r') as f:
                 lines = f.readlines()
            for i in range(len(lines)):
                if bon == True :
                    break
                for j in range(len(name)):
                    if name[j] == lines[i][j]:
                        if j == len(name)-1:
                            nmb_ligne = i
                            bon = True
                    else:
                        break
            if bon == True:
                print("On a un bon")
                if txtfile == "coord.txt":
                    buf = name + ":" + str(data_stored[0]) + "," + str(data_stored[1]) + "\n"
                elif txtfile == "zones.txt":
                    buf = name + ":" + str(data_stored[0]) + "," + str(data_stored[1]) + "," + str(data_stored[2]) + "," + str(data_stored[3])+ "\n"

                elif txtfile == "objets.txt":
                    buf = name + ":" + str(data_stored[0]) + "," + str(data_stored[1]) + "\n"
                elif txtfile == "options.txt":
                    buf = name + ":" + str(data_stored) + "\n"

                lines[nmb_ligne] = buf
                print(f"BUF: {buf}" )
                print(f'ALL LIST: {lines}')
                with open(cfg_path(txtfile), 'w') as f:
                    f.writelines(lines)
                


        

if __name__ == "__main__":

    list_items= [[982,523],[1038,544],[1025,542],[1078,558],[1068,561],[1126,583],[1022,581],[1072,597],[1067,602],[1118,620],[982,604],[1036,623],[937,577],[988,597],[896,560],[946,577],[934,536],[990,553]]
    coord = Donnees()



    #OK 
    """
    coordonnees = coord.get_txt_data("coord.txt","all")
    print(coordonnees)
    zones = coord.get_txt_data("zones.txt","all")
    print(zones)
    items = coord.get_txt_data("objets.txt","all")
    print(items)
    options = coord.get_txt_data("options.txt","all")
    print(options)
    test1 = coord.get_txt_data("coord.txt","Plus")
    print(test1)

    test2 = coord.get_txt_data("coord.txt","Icone consommables")
    print(test2)
    test3 = coord.get_txt_data("zones.txt","Zone etable")
    print(test3)
    test4 = coord.get_txt_data("zones.txt","Zone inventaire") 
    print(test4)
    test5 = coord.get_txt_data("objets.txt","Position 1a")
    print(test5)
    test6 = coord.get_txt_data("objets.txt","Position 9b")
    print(test6)
    test7 = coord.get_txt_data("options.txt","Enclos")
    print(test7)
    test8 = coord.get_txt_data("options.txt","Confidence")
    print(test8)
    """


    #OK
    """testcoord = [[100,100],[200,200],[300,300],[100,100],[200,200],[300,300],[100,100],[200,200],[300,300],[100,100],[200,200],[300,300],[100,100],[200,200],[300,300],[100,100],[200,200],[300,300],[100,100],[200,200],[300,300]]
    testzones = [[100,100,132,456],[200,200,132,456],[300,300,132,456],[100,100,132,456],[200,200,132,456],[300,300,132,456],[561,565,132,456]]
    testobjets = [[100,100],[200,200],[300,300],[100,100],[200,200],[300,300],[100,100],[200,200],[300,300],[100,100],[200,200],[300,300],[100,100],[200,200],[300,300],[100,100],[200,200],[300,300]]
    testoptions = ["Privé",200,10,1000,125,90]

    coord.save_txt_data("coord.txt","all",testcoord)
    coord.save_txt_data("zones.txt","all",testzones)
    coord.save_txt_data("objets.txt","all",testobjets)
    coord.save_txt_data("options.txt","all",testoptions)"""

    #OK
    """test1 = [123,456]
    test2 = [987,453,453,445] 
    test3 = [111,567]
    test4 = 786

    coord.save_txt_data("coord.txt","Plus",test1)
    coord.save_txt_data("zones.txt","Zone etable",test2)
    coord.save_txt_data("objets.txt","Position 2b",test3)
    coord.save_txt_data("options.txt","Delay mach",test4)"""

    ze = coord.get_txt_data("options.txt","all")
    print(type(ze["Emotes"]))
    print(ze)
    
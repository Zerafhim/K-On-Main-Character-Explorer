from characters import Character


k_On = [
    "Mio Akiyama",
    "Yui Hirasawa",
    "Ritsu Tainaka",
    "Tsumugi Kotobuki",
    "Azusa Nakano",
]

listchar = []
mio_akiyama = Character("Mio Akiyama", 17, "Female", 160, 54, "Bassist", 
                         "bassist and songwritter in band HTT. her pesonality is intelligent and discipline but she is so shy and coward, althrough she is so cute ")
yui_hirasawa = Character("Yui Hirasawa", 17, "Female", 156, 50, "Guitarist", 
                         "Main character in K-On and Main Guitarist in band HTT , her personality is cheerful and love eat some food especially dessert")
ritsu_tainaka = Character("Ritsu Tainaka", 17, "Female", 154, 48 , "Drummer", 
                          "drummer also main leader in HTT, her personality is hyperactive and easy going ")
tsumugi_kotobuki = Character("Tsumugi Kotobuki", 17, "Female", 157, 53, "Keyboardist", 
                             "keyboard in band HTT, her personality is so calm and friendly , and she is most richest in band Houkago Tea Time")
azusa_nakano = Character("Azusa Nakano", 16, "Female", 150, 46, "Guitarist", 
                         "youngest member in HTT also secondary guitarist , her personality is serious for training but she is softly")

listchar.append(mio_akiyama)
listchar.append(yui_hirasawa)
listchar.append(ritsu_tainaka)
listchar.append(tsumugi_kotobuki)
listchar.append(azusa_nakano)

listchar = [
    mio_akiyama,
    yui_hirasawa,
    ritsu_tainaka,
    tsumugi_kotobuki,
    azusa_nakano
]        

def filter_character():
    print("\n===Filtered characters===")
    print("1. Guitarist")
    print('2. Bassist')
    print("3. Drummer")
    print("4. Keyboardist")
    
    choice = input("enter positions : ")
    
    positions = {
        "1": "Guitarist",
        "2": "Bassist",
        "3": "Drummer",
        "4": "Keyboardist"
    }

    selected_position = positions.get(choice)

    if selected_position is None :
        print("invalid input")
        return
    
    print("\n===Selected Position===")
    
    found = False
    
    for character in listchar:
        if character.position.lower() == selected_position.lower():
            print(character)
            Found = True
            
    if not Found:
        print("character is not found")

while True:
    print("=======================")
    print("         K-On!!        ")
    print("=======================")
    print("1 . view member HTT ")
    print("2 . Detail Characters ")
    print("3.  Filter position ")
    print("4 . Exit")
    print("=======================")
    
    choice = input("enter : ")
    
    if choice == "1":
        print(k_On)
            
    elif choice == "2":
        for i, character in enumerate(listchar, start=1):
            print(f"{i}. {character.name} ")
            
        select_char = input ("enter 1-5: ")
        if select_char.isdigit():
            index = int(select_char) -1
            
            if 0 <= index < len(listchar):
                print("\n===Character details===")
                print(listchar[index])
            else:
                print("character is not available")
                
        else:
            print("Invalid input")
            
    elif choice == "3":
        filter_character()
            
    elif choice == "4":
        exit = input ("are u sure want to exit (y/n) (case insensitive) : ")
        if exit == "y":
            print("thank you for enjoy with Houkago Tea Time")
            break
        else:
            continue
    
    else:
        print("invalid menu")
from main import List

listchar = []
mio_akiyama = List("Mio Akiyama", 17, "Female", 160, 54, "bassist")
yui_hirasawa = List("Yui Horasawa", 17, "Female", 156, 50, "guitar")
ritsu_tainaka = List("Ritsu Tainaka", 17, "Female", 154, 48 , "drummer")
tsumugi_kotobuki = List("Tsumugi Kotobuki", 17, "Female", 157, 53, "keyboard")

while True:
    print("=======================")
    print("     K-On!! member     ")
    print("=======================")
    print("1 . view characters ")
    print("2 . exit")
    print("=======================")
    
    choice = input("enter : ")
    
    if choice == "1":
        listchar.append(mio_akiyama)
        listchar.append(yui_hirasawa)
        listchar.append(ritsu_tainaka)
        listchar.append(tsumugi_kotobuki)
        listchar.append(List("Azusa Nakano", 16, "Female", 150, 46, "guitar"))
        
        print(mio_akiyama)
        print(yui_hirasawa)
        print(ritsu_tainaka)
        print(tsumugi_kotobuki)
        print(listchar[-1])
        
    elif choice == "2":
        exit = True
        print("thank you for enjoy with Houkago Tea Time")
    
    else:
        print("invalid menu")
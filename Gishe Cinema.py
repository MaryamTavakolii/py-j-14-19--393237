

gheymate_kol=[]
tedad_bilite_adi=0
tedad_bilite_vip=0



while True:
     print("wellcome to cinema!")

     while True:
        menu_gishe_cinema=input("1.kharide bilite adi 100\n2.kharid bilite vip200\n3.takhfif\n4.factor\n5.exit\n")
        match menu_gishe_cinema:
            case"1":
                 tedad=int(input("chand ta bilite adi mikhay?"))
                 tedad_bilite_adi+=tedad
                 gheymate_adi=int(tedad*100)
                 gheymate_kol.append(gheymate_adi)
                 print(tedad,"kharidari shod!",gheymate_adi)
            case"2":
                 tedad=int(input("chand ta bilite vip mikhay?"))
                 tedad_bilite_vip+=tedad
                 gheymate_vip=int(tedad*200)
                 gheymate_kol.append(gheymate_vip)
                 print(tedad_bilite_vip,"kharidari shod!",gheymate_vip)

            case"3":
                mablagh_kol_takhfif=sum(gheymate_kol)
                if tedad_bilite_adi+tedad_bilite_vip >5:
                     takhfif=mablagh_kol_takhfif*0.15
                     mablaghe_akhar=mablagh_kol_takhfif-takhfif
                     print("mablaghe pardakhti ba takhfif:",mablaghe_akhar)

                else:
                     takhfif=0
                     print("takhfif nadari!")
                    
                     

            case"4":
                mablagh_kol_takhfif=sum(gheymate_kol)
                if tedad_bilite_adi + tedad_bilite_vip>5:
                     mablaghe_akhar=mablagh_kol_takhfif-takhfif
                     print("shoma bishtar az 5 bilit kharidin!")
                     print("mablaghe pardakhti ba takhfif:",mablaghe_akhar)
                else:
                     takhfif=0
                     mablaghe_akhar=mablagh_kol_takhfif-takhfif

                print("------FACTOR------")
                print("tedad bilite adi:",tedad_bilite_adi)
                print("tedad bilite vip:",tedad_bilite_vip)
                print("mablaghe kol:",mablagh_kol_takhfif)
                print("mablaghe takhfif:",takhfif)
                print("mablaghe pardakhti:",mablaghe_akhar)

            case"5":
                  print("khodafezzzzz!")
                  break
                
                
                

                               
                      
                  
                                
                  
                  
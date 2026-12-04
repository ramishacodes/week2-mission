Total_amount = 25000
cheshta=0
while cheshta<3 :
    PIN= input("PIN likhun:")
    if PIN == "1234":
        Joto_amount_nibe= int(input("withdraw:"))
        if Joto_amount_nibe % 500 != 0:
           print("amount 500 er gunitok howa lagbe")
        elif Joto_amount_nibe > 20000:
           print("amount 20000 er beshi newa jabe na")
        elif Joto_amount_nibe > Total_amount:
           print("insufficient balance royeche apnar")
        elif Joto_amount_nibe == 0:
           print("ERROR")
        else:
           print(f"Apni pachen {Joto_amount_nibe} = ({Joto_amount_nibe//1000} x 1000) + ({Joto_amount_nibe%1000//500} x 500), baki royeche balance {Total_amount - Joto_amount_nibe}")
        
        break
    cheshta= cheshta + 1
    if PIN != "1234":
        print("wrong PIN")
else:
    print("Account blocked")
    

    

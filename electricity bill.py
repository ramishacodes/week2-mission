Customer_name = input("customer name: ") 
Total_unit = input("total unit: ")
Demand_charge = 50.00 

if float(Total_unit) >=0 and float(Total_unit) <= 75:
    bill = (float(Total_unit) * 5.00) + Demand_charge 
    VAT = bill * 0.05
    total_bill = bill + VAT 
    print(f"Customer name: {Customer_name}, apnar total bill: {total_bill} taka")
elif float(Total_unit) >=76 and float(Total_unit) <= 200:
    bill = 75*5 + (float(Total_unit)-75)*7.00 + Demand_charge
    VAT = bill * 0.05
    total_bill = bill + VAT
    print(f"Customer name: {Customer_name}, apnar total bill: {total_bill} taka")
elif float(Total_unit) >=201 and float(Total_unit) <= 300:
    bill = 75*5 + 125*7 + (float(Total_unit)-200)*8.00 + Demand_charge
    VAT = bill * 0.05
    total_bill = bill + VAT
    print(f"Customer name: {Customer_name}, apnar total bill: {total_bill} taka")
elif (float(Total_unit)) >=300:
    bill = 75*5+125*7+100*8+(float(Total_unit)-300)*10.00 + Demand_charge
    VAT = bill * 0.05
    total_bill = bill + VAT
    print(f"Customer name: {Customer_name}, apnar total bill: {total_bill} taka")
else:
    if float(Total_unit) < 0:
        print("unit minus hote pare na")
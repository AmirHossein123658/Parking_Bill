#in the name of god
#Parking Project
#Programmer:Amirhodssein Ahmadi
#نرخ پارکینگ
FREE_MINUTES = 15
FIRST_HOUR = 20000
NEXT_HOUR = 15000
DAILY_CAP = 150000
#عنوان برنامه

print("=" * 35)
print(" Parking Ticket Calculator")
print("=" * 35)
#دریافت ورودی

Car_Count = 0
Free_Cars = 0 
Total_Income= 0
#پیدا کردن بیشترین قبض 

Fee_Max = -1
Max_Plate = ""
#حلقه دریافت ورودی 

while True:
    print()
    #دریافت پلاک
    
    Plate = input("Plate: ").strip()
    #شرط پایان حلقه
    
    if Plate.lower() == "end":
        break
    #جلوگیری از ورود مقادیر خالی
    
    if Plate == "":
        print("*Plate Cannot Be Empty*")
        continue
    #دریافت مدت پارک
    
    while True:
        Minutes_Park = input("Parked Minutes: ").strip()
    #بررسی عددی بودن ورودی
    
        if Minutes_Park.isdecimal() and int(Minutes_Park) > 0:
            minutes = int(Minutes_Park)
            break
        
        print("Please enter a positive whole number.")
        #محاسبه هزینه پارکینگ
        
    if minutes <= FREE_MINUTES:
            fee = 0
    #تبدیل مدت پارک به ساعت    
        
    else:
            Horse = ( minutes + 59) // 60
    #محاسبه مبلغ
    
    if Horse == 1 :
         fee = FIRST_HOUR
    else:
        fee = FIRST_HOUR + (Horse - 1)* NEXT_HOUR
    #محدود کردن هزینه    
                 
    if fee > DAILY_CAP:
            fee = DAILY_CAP
    #به‌روزرسانی آمار
    
    Car_Count += 1 
    Total_Income += fee
    
    if fee == 0:
        Free_Cars += 1
    #پیدا کردن گران‌ترین ماشین   
                    
    if fee > Free_Cars:
         Fee_Max = fee
         Max_Plate = Plate
    #نمایش هزینه ماشین
    
    print(f"{Plate}: {minutes} minutes = {fee:,} Toman")
    #گزارش کلی    
    
print("</>")
print("♦" * 45)
print("*FINAL REPORT*")
print("•" * 45) 

if Car_Count == 0 :
    print("No Cars Were Recorded Today")
#محاسبه درآمد

else:
    Average_Fee = Total_Income / Car_Count
#چاپ گزارش نهایی

    print(f"Cars: {Car_Count}")
    print(f"Free cars: {Free_Cars}")
    print(f"Total income: {Total_Income:,} Toman")
    print(f"Highest fee: {Fee_Max:,} Toman")
    print(f"Plate: {Max_Plate}")
    print(f"Average fee: {Average_Fee:,.2f} Toman")

print("=" * 40)
    
                      



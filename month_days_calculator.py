# month_days_calculator.py

month = int(input("enter month (1-12): "))
year = int(input("enter year: "))

if month==2:
    if (year %400==0) or (year%4 ==0 and year %100 !=0) :
        print("febuary has 29 days(leap year).")
    else:
        print("february has 28 days.")

elif month in [1,3,5,7,8,10,12]:
    print("this months has 31 days.")

elif month in [4,6,9,11]:
    print("this mnths  has 30 days")

else:
    print("invalid month! please enter 1 to 12.")
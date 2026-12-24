
# 1. check username and password..........

correct_username="km@1254"
correcct_password="123456"


username=input("enter username :")
password=input("enter password : ")

if username==correct_username and password==correcct_password:
    print("..........welcome........")

elif username==correct_username and password!= correcct_password:
    print("Wrong password")

elif username!=correct_username and password== correcct_password:
    print("Wrong username")
    
else:
    print("Access denied")

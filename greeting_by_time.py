#greeting_by_time

hour = int(input("enter hour (0-23): "))

if hour>5 and hour<11:
    print("Good Morning")

elif hour >12 and hour<16:
    print("Good Afternoon")

elif hour > 17 and hour < 20:
    print("Good Evening")

elif hour > 21 and hour<23 or hour >0 and hour< 4:
    print("Good Night")

else:
    print("invalid hour please enter 0 to 23.")

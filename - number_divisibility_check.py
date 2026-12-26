number = int(input("enter number : "))

if number % 3==0 and number % 5==0:
    print("FizzBuzz")

elif number %3 ==0:
    print("Fizz")

elif number %5==0:
    print("Buzz")

else:
    print("this number don't divided by 3 and 5 : ", number )
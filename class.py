name = 'adu'

print(name.isalpha())#check is alphabet
print(name.isdigit())#check the number
print(name.isalnum())# letter + number
print(name.islower())# makes lower
print(name.isupper())# makes upper

is_completed =True

print(type(name))

#password checker
def check_password(pas):
    if len(pas) < 8:
        print("Password too short")
    if pas.islower():
        print("Password needs an uppercase ")
    if pas.isupper():
        print("Password needs a lowercase ")
    if pas.isalpha():
        print("Password needs a number")
    else:
        print("Password is strong")


#password=input('enter ur password')
#check_password(password)


def fizz_buzz_check(num):
    if num%3==0 and num%5==0:
        print ("fizzbuzz")
    elif(num%3==0):
        print("fuzz")
    elif(num%5==0):
        print("buzz")
    else:
        print("none")

#number= input('enter a number : ')
#number_int = int(number)
#fizz_buzz_check(number_int)  

def cheker(num):
    if (num % 2 != 0):
        print("werid  and odd")
    elif(num%2 ==0 and 2<num and num<5):
        print("not werid ")
    elif(num%2 ==0 and 6<num and num<20):
        print("werid ")
    elif(num%2 ==0 and num>20):
        print("not weid")
    else:
        print("none ")

number1  = input('Enter the numberr :  ')
numch = int(number1)
cheker(numch)
 
def show(a,b):
    print(a+b)
    print(a-b) 
    print(a*b)

show(6,7)  


   
   
   


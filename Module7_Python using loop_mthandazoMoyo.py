# This program will check if numbers are odd or even

#list of numbers 
numebers= [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15]

#loop for numebr list 
for number in numebers:
    if (number % 2==0):
        print(str(number)+ " is even")
    else:
        print(str(number)+ " is odd")
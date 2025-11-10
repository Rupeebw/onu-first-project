#Basic calculater with four funtions and a costom display 

print("welcome to the worlds most boring calculater")

#get numbers from the user

num1=float(input("Enter first num: "))
num2=float(input("Enter second num: "))

#ahow options

print("Chose from the given operations")
print("1.addition")
print("2.subtration")
print("3.multiplication")
print("4.division")

#Get users choise

choice=input("Enter your choise (1/2/3/4): ")

if choice == '1':
    result = num1+num2
    operation = "addition"
elif choice =='2':  
     result = num1-num2
     operation = "subtraction"
elif choice =='3':
     result = num1*num2
     operation = "multiplication"
elif choice =='4':
      if num2 !=0:
         result= num1/num2
         operation = "division" 
else:
    print("Error: Cannot divide by zero! ") 
    exit() 

else:
    
     
  
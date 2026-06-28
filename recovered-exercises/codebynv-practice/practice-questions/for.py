#prectice que for conditional statement
age = int(input("Enter Your Age : "))
if(age<13):
    print("Child")
elif(age>13 & age<18):        #we can also write age instead of &
    print("teenage")
elif(age>18):
    print("adult")
else:
    print("yha bhi option me rakha hai 😭")        
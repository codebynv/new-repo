#website things by using python

username = input("Enter Username = ")
password = input("Enter Password = ")

if(username == "admin" and password == "pass"):
    print("You LoOGIN sUCcssfully ")
elif(username != "admin"):
    print("Wronge username")
else:
    print("wronge password")        

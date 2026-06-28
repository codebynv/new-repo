#nested

username = input("Enter Username = ")
password = input("Enter Password = ")

if(username == "admin" and password == "pass"):
    print("You LoOGIN sUCcssfully ")
else:    
    if(username != "admin"):
       print("Wronge username") # khali ahiya indemtation nati space nati toh bhi error show krtu tu hat's off to compiler 
    else:
       print("wronge password")        


# we can write multiple if but elif always comes with if and else alwa ys one time
# if sare check honge elif tabhi check hoga jab if wronge hai and else toh tabhi check hoga jab sare galat hai 
# solo if possible but naver solo elif and else  
#match case 
color = input("Enter Color : ")
match color:             # same as case ni jem
    case "green":
       print("Go")
    case "Yello":
        print("Look")    
    case "Red":
       print("Stop")
    case _:
        print("na kre jnab na kre")    
            
    
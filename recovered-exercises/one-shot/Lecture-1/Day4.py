# ----------------------------------------------------
# DAY 4: Variables in Python
# ----------------------------------------------------
#variable = value 
# Variables store data values
name = "siri "              #(string store krai hai hmne ) string menas kisi words ka ya sentance ko ya mix of words ko multiple words ko progrm k andar likh
                                                # likhne k liye  double qoute use krte hai you can use single/double/tripple  but double is good 
age = 97            #int
percentage = 99.5    #float 

# Printing variable values
print("Name:", name)            #pela name print thase and pachi varible  print(variablename) no using qoute for printing variable  
print("Age:", age)
print("Percentage:", percentage) 
print() # for blank sapce blank line 
print (type(name))          #str can word paragraph sentance 
print (type(age))               #for printing data type which data type you print   
print (type(percentage))





# Variables can change during program runtime
age = 19                    #upar 18 tha age ab 19 ho gya means varible value can cahnge smje 
print("\nUpdated Age:", age)

# Valid variable examples
my_name = "Amit"
rollNumber = 23
total_marks = 450
helloworld = 6 

print("\nMore variables:")
print(my_name)
print(rollNumber)
print(total_marks)

# Invalid variable examples (just printed as text, not executed)
print("\nInvalid variable examples:")
print("1age  -> cannot start with number")
print("my age -> no spaces allowed")
print("my-age -> hyphen not allowed")

print("\nDay 4 Completed.")


# Valid identifiers
my_var = 10
_var2 = 20
age1 = 25
Age = 30   # Case-sensitive: 'Age' alag hai 'age' se

print(my_var, _var2, age1, Age)

# Invalid identifiers (ye comments me dikhaye gaye hai, run nahi honge)
# 2var = 10       # ❌ Number se start nahi ho sakta
# my-var = 15     # ❌ Hyphen allowed nahi hai
# for = 20        # ❌ Keyword nahi use kar sakte
# my var = 25     # ❌ Space allowed nahi hai
# my$var = 30     # ❌ Special character $ allowed nahi hai

# # Write a program that asks the user for their name and age, then prints a
# # sentence like: Hello name , you are age years old
# name = input("enter your name => ")
# age = int(input("enter your age =>"))

# print("Hello ",name,"you are ",age,"years old")


# #que 2 use 2 input lo sum dif and dev

# one = int(input("enter num one "))
# two = int(input("enter num two "))

# sum = one + two
# dev = one - two
# dif = one / two

# print("sum is ",sum)
# print("dev is ",dev)
# print("dif is ",dif)



# # #que 3 Ask the user to enter two integers and one float. Convert them all to floats 
# # # and print their average.


# #pelu kam 2 int than 1 float than 3 ney float ma krsru than avg done ?

# a = int(input("Enter A 1st number = "))
# b = int(input("Enter A 2nd number = "))
# c = float(input("Enter A 3rd number = "))

# print(type(a) ,  type(b))
# #a and b ne e and f ma store krvaya as a float typecasting thi 
# e = float(a)
# f = float(b)

# print(type(e) ,  type(f))

# avg = (e+f+c)/3
# print("avg is = ",avg)


# Q4. The user enters a string containing a number (e.g., "45" ). 
# Convert it to:
# • an integer
# • a float
# • a string again
# Print all three values with their types.

# strr = input("enter a string as a number ")
# print("you entred ", strr)
# print(type(strr))

# i = int(strr)
# print(type(i))
# print(i)

# f = float(strr)      #floart(i) 
# print(type(f))
# print(f)

# st = str(strr)        #str(i) , str(f) 
# print(st)
# print(type(st))


#Q5. Evaluate and print the result of the following expression
# z = 17 + 3 * 2 ** 2
# print(z)

#Q6. Write a program to swap values of two numbers entered by the user

# onee = int(input("enter a 1st number"))
# print("the 1st number is ",onee)

# twoo = int(input("enter a 2nd number"))
# print("the 2nd number is ",twoo)

# temp = onee
# onee = twoo
# twoo = temp 

# print("the 1st number is ",onee)
# print("the 2nd number is ",twoo)


#pela celcius lesu as as tring tene flaot ma krsu than ferhanhit nusutr than print the F value

# ce = input("enter celcius value which is strored as string")
# print(type(ce))

# fl = float(ce)
# print(type(fl))

# Fe = (fl * (9/5)) + 32
# print("farenheit is = ",Fe)

#user jode thi radius levani as a string than formula of area of circle than print

# ac = float(input("enter value of radius = "))
# print("the radius is ",ac)


# area = 3.14 * ac * ac

# print("the area of circle is = ",area)


#pela 3 input lo as a float and sutr lagavine intrest 

# P = float(input("Enter A 1st number = "))
# R = float(input("Enter A 2nd number = "))
# T = float(input("Enter A 3rd number = "))

# SI = (P * R * T)/100
# print(SI)


#Q10. Take a decimal number as input (like 45.78 ) and output its:
# • integer part - 45
# • fractional part - .78

ten = float(input("enter a number "))
print(int(ten))

print(ten-int(ten))
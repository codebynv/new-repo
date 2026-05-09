#type conversion (implicit)

a = 2
b = 3.50

sum = a + b    #koi bhi arithmatic operation perform kr rhe hai toh python automatically intiger ko float me convert kr dega 
                        #kyuki float bda hai as compair int , float k andar jyada data store ho shkta hai float is supearar compair int 

                        #compiler automatically float smjega kyuki woh bda hau so 2 + 3.50 naah 2.0 + 3.5 = 5.5 smje 
                        #python autmatically type conversion kr chhuka hoga jab answer print krvaoge tb (caled type conversion auto thay )

print ("sum is :", sum)



# lekin hm ab  a = 2 isme joh a hai usme kisi string ko store kra lete hai vese a k andar string hi hai number, number hi hai 2 cross cehck mate 



#casting conversion 
c = "5"
D = 6
# D = 6.0
print( type(c) )
print( type(D) )

# print("sum is :", c + D)  isko commnet kr rhe hai taki eroor na aye answer me 
#eroor ayega 
#khe rhe hai ki string aap string ko hi add kra shkte ho not string to int or string to float smje 
#so python ne hmare liye is type conversion ko nai kiya  lekin hm cahhte ho string ko force fully int me convert kr shkte the 
#or usi manual way ko hm type casting khet the 


# so string ko floating value k andar add krna allowd nai hota 



#type casting k louye hm kuch unction ho use krenge python k adnar 
# ex hme kisi bhi value ko toh =>   int ( value )   { joh bhi value hogi woh int me convert ho jayegi}


#so string ko type cast krne k liye likh shkte hai 

print("str to int ")

x =  int("5")
y = 5.25


print(type(x))
print ("sum is :", x + y)

print()
print()

print(" str to  float ")

h =  float("5")
i = 6.25


print(type(h))
print ("sum is :", h + i)

#toh jab bhi variable = "5" esi value hogi toh hm type cast krenge 
#obeosily agar hm apna nam words ya latter likhenge toh woh chhez type caste nai hogi smje usme eroor ajayega jese ki 
"""
print(" str to int or float  ")

h =  float ("Shruti")
j =  int ("Shruti")
i = 6.25


print(type(h))
print(type(j))
print ("sum is :", h + i)               #eroor ayega  jab wha par valid number hoga tabhi type cast work krengi 
print ("sum is :", j + i)

"""
#type cast tabhi work krti hai jab dusre type k andar esa data ho joh hamre naye type me fit in ho paye smjee vrna ayga eroor so upar wale ko krdo commnet
print()
print()

print("have revrse : float  to string")

t = 4.25        #float value 
l = str("t")
# means indirectly means   { t = str("4") } 4.25 float chhe ene str ma convert krishu !

print (type(l))
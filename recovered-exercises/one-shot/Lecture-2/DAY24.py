# hm kisi bhi string ki length ko find kr sahkte hai by using length function 
# fun abhi aye toh gabhrana mt badme usko achh se smjenge 
# think like that fun is magical word : usko likh ne se hmara operation perform ho jata hai 
# in build fun hote hai ,,,,, jese len joh strign ki length ko find krne k liye use hota hai taht fun



str = 'Radhe Radhe'
print(len(str))




str1 = 'Radhe Radhe'  #space bhi print hogi 
len1 = len(str1)
print(len1)



str1 =  "Hello" 
str2 =  "bhavi"

finalstring1 = str1 + ' ' + str2  
finalstring2 = str1 + " " + str2   # bich me ek khali string add krna bhi valid hai 
finalstring3 = str1 + ''' ''' + str2

print (finalstring1)  #phele hmne finalstring1 print krvai and uske bad hmne uski length print krva di  
len2 = len(finalstring1)
print(len2)



print (finalstring1)
len2 = len(finalstring1)
print(len2)



#jab bhi kisi string ki length calculate hoti hai toh toh empty space hai toh uski woh bhi count hota hai 
# (agar hai toh) don't / naver ignore that so conclusion is ki lenfth k andar space,special cahracter infact 
#digits bhi count hote hai 
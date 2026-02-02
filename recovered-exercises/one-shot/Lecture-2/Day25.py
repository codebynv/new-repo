#indexing 
# mostly har lan me aati hai yeh 
#jab bhi indexing create hoti hai python k andar toh internally us string k sare character ko ek
#index mil jata hai { index => position of character think like that }


#python k andar string ki numbering hmesha zero se start hoti hai insted of one 


# like =>    Hello Shruti 
# isme  H:0  ,, o => 4 and and and bichme joh psace ya underscore(special cahracter hote hai)
# unko bhi count krna hai ek space toh ek number 2 toh 2 numebr smje ,,  S => 6 and i =>11   


#index help to acses character means position se woh character milta hai direct 
#like upar se => if we entered 3 than it will give l smje for ,, 5 means space 



str = 'Radhe Radhe'
ch =   str[4]
print(ch)    #yad rhe start from zero and bichme space ya special ch ho toh count them also 


str1 = 'Radhe Radhe G'
print(str1[12])

#replcae krvana not possible  (string me )asign is not allowed in python  


#so index ki form me you can acses characetr but you can't manuplate modify
#continue for skio current iteration
# and going to next iteration 
#i prenited all odd number bew 1 to 10


i = 1
while(i<=10):
    if(i % 2 == 0): 
        i = i + 1   #continue se niche ka sb skip hota hai and phir se jata hai upr so hm iterator bhi idhar likhnge
        continue  
    print(i)
    i = i + 1   #updation statement hai don't forgot if we forgot than infinite loop 
    
      

print("Outside of loop now...")






























# for i in range(1, 20):
#     if i == 10:
#         continue # continue the loop for the next iteration here itself
#     print(i)

    
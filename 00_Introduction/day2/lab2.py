print("--------A--------")
members = {
    101 : "Hana",
    102 : "Karim",
    103:"Salma",
    104: "Omer",
    }
print(members)
newSet=set()
newList=list()

print("--------B--------")
while True:
    card_num=int(input("Please Enter Card Number  And Enter 0 to Exit : ")) 
    if card_num in members.keys():
        print("Founded !")
   
    elif card_num == 0:
        break
    else:
        print("Not Founded Card")
    newSet.add(card_num)
    newList.append(card_num)
  
print("----------------C------------------")
print(newSet)
print(newList)






# #print(counter)
# print(len(n))
# print(len(y))
#print(members)
# newlist=[]
# for i in members.keys():
#     newlist.append(i)

# while True :
#     card_num=int(input("Please Enter Card Number  And Enter 0 to Exit : "))
#     if card_num == 0:
#         print("Exit !")
#         break
#     else:
#         for i in newlist:
#             if i==card_num:
#                 print("Founded")
#             if i != card_num :
#                 print("Not Founded")
            
# x=[]
# for i in members.keys() :
#      x.append(i)
# print(x)



    
#     # elif x[] == card_num :
#     #     print("Founded") 
#     # else:
#     #     print("Not Founded")

    

# print("-------- Search Name by Card--------- ")
# # for( i,y) in ( members.keys(),members.values()) :
# #     x=int(input("inter card Number to Search Name :"))
# #     if i == x:
# #         print(" this Card hase Name : " + str(y))
# # x=True
# # while x :
# #     for i in members.keys() :
# #         card_num=int(input("Please Enter Card Number  And Enter 0 to Exit : "))
    
# #         if i == card_num :
# #             print("Founded")
            
# #         elif card_num == 0 :
# #             print("Exit")
# #             break
# #         else:
# #             print("Not Founded")
# #             break
    
    
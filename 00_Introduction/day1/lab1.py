print("Welcome  to Nile Star Cinema")
normal_ticket=90
child_dis= 0.5
older_dis=0.3
price_dis=0
total_price=0
area=""

#id_stu=False
# please do not change these values

name_customer=input("please inter name of customer : ")
age_customer=int(input("please inter age of customer : "))
num_ticket=int(input("please inter number of tickets : "))

if age_customer <12:
    price_dis=child_dis * normal_ticket
    area="child"
elif age_customer>=60:
    price_dis=older_dis * normal_ticket
    area="older"
else:
    if age_customer > 12 and age_customer <17:
        print(" Is customer have Id Student please inter 1 is ture 0 is false ")
        id_stu=int(input())
        if id_stu==1 :
            price_dis= 0.2 * normal_ticket
            
    else:
        price_dis
        area="young"

#total_price_dis= num_ticket * price_dis
total_price= num_ticket * normal_ticket - num_ticket * price_dis

print("-----------receipt -----------")
print(f"Name of customer is {name_customer} ")
#print(name_customer)
print(f"Area of customer is {area} ")

print(f"numbers of ticket is {num_ticket}")
#print(num_ticket)
print(f"total_price is: {total_price}")
#print(total_price)




print("--------program2 --------")

seats = 120
#take_seats = num_ticket
take_seats = int(input("inter number of take_seats :"))
num_ticket_p2= int(input("please inter number of tickets :"))
av_seats = seats - take_seats

if av_seats >= num_ticket_p2:
    print("ok taken ")
    av_seats -=num_ticket_p2
    print("avabiles seats is :")
    print(av_seats)
else:
    print("sorry no seats avalabiles")
    print(av_seats)















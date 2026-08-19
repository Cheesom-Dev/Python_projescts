base_price = 15
age = int(input("How old are you: "))
seat_type = "Gold"
show_time = "Evening"

if age > 17:
    print ("user is eligible to book a ticket")

if age >= 21:
    print("User is eligible for Evening shows")
else :
    print("User is not eligible for evening shows")

is_member = True
is_weekend = False

discount = 0
if is_member and age >= 21: 
    discount = 3
    print("User qualifies for membership discount")
else :
    print("user does not qualify for membership discount")
print(f"Discount: {discount}")

extra_charges = 0
if is_weekend or show_time == "Evening" :
    extra_charges = 2
    print("Extra charges will be applied")
else:
    print("Extra charges will not be applied")
print(f'extra charges : {extra_charges}') 

if age >= 21 or age >= 18 and (show_time != "Evening" or is_member):
    print("Ticket booking condition satisfied")
    service_charges = 0
    if seat_type == 'Premium':
        service_charges = 5
    elif seat_type == "Gold" :
        service_charges = 3
    else :
        service_charges = 1
    print (f'Service charges: {service_charges}')
    
    final_price = base_price - discount + service_charges + extra_charges
    print(f'Final price of ticket is {final_price}')
else :
    print("Ticket booking failed due to restrictions")

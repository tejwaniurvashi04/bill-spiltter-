print("welcome to the Bill Spitter App!")
print()


bill_amount=float(input("Enter total bill amount:"))
number_of_people=int(input("Enter number of people:"))
tip_percentage=int(input("Enter tip percentage(0/5/10/15/20):"))
print("")


if number_of_people<=0:
    print("ask again")



Tip_amount=tip_percentage * bill_amount/100
Final_bill = bill_amount+Tip_amount
Per_person=Final_bill/number_of_people
print("")

print("final bill")



















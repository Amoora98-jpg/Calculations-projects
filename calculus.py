#Here you can make calculations projects!
#First  Tip calculator
#Just calculating the shared bill after adding the tip percentage.
bill =float(input("Enter bill amount:\n"))
num_of_people = int(input("Enter number of people:\n"))
tip = float(input("Enter tip amount:\n"))
# here you get divided bill per person first then get the tip amount per person
shared_bill = bill/num_of_people
tip_per_person = shared_bill * tip/100
#ADD PRINT TO CHECK THE NUMBERS
print(shared_bill)
print(tip_per_person)
#then get the total amount to be paid
total = round(shared_bill + tip_per_person, 2)
print(f"Each person pays ${total}")
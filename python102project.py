# Project : Calculate age from date of birth 

# import needed library 
import datetime as dt

# Creating function receives input(name, birth date) to calculate peoples' ages .
def age_cal():
    
    numberofppl = int(input("How many people do you want to enter?"))
    print(f"Total People: {numberofppl}")
    people = []

    for i in range(numberofppl):

        the_name = input("Please enter your name :")
        birth_date_input = input("please enter your birth date (dd-mm-yyyy):").strip()


        try:
            birth_date = dt.datetime.strptime(birth_date_input, "%d-%m-%Y").date()
            day_name = birth_date.strftime("%A") 
            today = dt.date.today() 
            age = today.year - birth_date.year - ((today.month, today.day) < (birth_date.month,birth_date.day ))
            

            person = {"name": the_name, "birth_date": birth_date, "birth_day": day_name}

            people.append({**person, "age": age})
    
        except ValueError:
            print("Invalid date.") 
    #Organize people from the oldest to the youngest then display name
    # and do the opposite (from the youngest to the oldest) 
    sorted_people = sorted(people,key=lambda p:p["age"], reverse=True)
    sorted_people_second = sorted(people, key=lambda p: p["age"])
    print(sorted_people)

    if len(people)<2:
        find_older_younger
        return people
    else:
        print("People form Oldest to youngest:")
        for person in sorted_people: 
            print(f"{person ['name']} is {person['age']} years old! He/She was born on {person['birth_day']}")

        print("People form youngest to oldest:")
        for person in sorted_people_second:
            print(f"{person ['name']} is {person['age']} years old! He/She was born on {person['birth_day']}") 
    
    people_born_on_sunday(people)#recall function 
    return people


def find_older_younger(people):# Display the name of the oldest and the youngest persons in the dictionary. 

    if len(people) < 2 :
        print("There is No older or younger person") 
        return
    oldest = max(people, key=lambda p: p["age"])
    youngest = min(people, key=lambda p: p["age"])

    print(f"{oldest['name']} is the oldest.")
    print(f"{youngest['name']} is the youngest.")


# This Function print only people who were born on SUnday
def people_born_on_sunday(people):

    print("People who were born on Sunday:")

    found = False 

    for person in people: # Go through the dictionary to extract people who born on Sunday
        if person["birth_date"].weekday() == 6:
            print(person["name"])
            found = True

    if not found: #If no one was born on Sunday it will disoldisplay this message 
        print("No one was born on Sunday.")

    

# Invoking the Function (MAIN PROGRAM) 

people_list = age_cal()

find_older_younger(people_list)




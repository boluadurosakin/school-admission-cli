from logic import assign_school


def get_valid_age() -> int :
    while True :
        try:
            age = int(input("How old are you:"))

            # Invalid Age ranges
            if age < 0 or age > 99:
                print("Please input a valid age!")
                continue
            return age
        except ValueError:
            print("Invalid Input!!!, Please input your age in number only")


# Main Program Looped
while True :
    last_name = input("Enter your lastname:").strip()
    first_name = input("Enter your firstname:").strip()
    age = get_valid_age()
    category = assign_school(age) 
    if category == "INELIGIBLE" :
        print("Your child is currently Ineligible to start schooling in your country")
    elif category == "PRIMARY SCHOOL" :
        print(f"Dear {first_name}, you have been admitted into PRIMARY SCHOOL.")
    elif category == "SECONDARY SCHOOL" :
        print(f"Dear {first_name}, you have been admitted into SECONDARY SCHOOL.")
    elif category == "ADULT" :
        print(f"Dear Mr {last_name}, You are ineligible for our basic education System. \n"
            "Kindly try our Adult Education Portal.")
    again = input("Would you like to register another student? Y/N").strip().upper()
    if again != "Y" :
        print("Thank you \nGoodbye")
        break


    


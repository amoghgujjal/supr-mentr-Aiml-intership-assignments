# Function to categorize age
def get_age_category(age):
    if age <= 12:
        return "Child 👶"
    elif 13 <= age <= 19:
        return "Teenager 🎓"
    elif 20 <= age <= 59:
        return "Adult 💼"
    else:
        return "Senior Citizen 👴"

# Function to generate message
def generate_message(name, age, hobby):
    category = get_age_category(age)

    print("\n===== USER PROFILE =====")
    print(f"Name   : {name}")
    print(f"Age    : {age}")
    print(f"Status : {category}")
    print(f"Hobby  : {hobby}")

    print("\n✨ Personalized Message:")
    print(f"Hi {name}, as a {category}, it's awesome that you love {hobby}!")

# Main Program
name = input("Enter your name: ")
age = int(input("Enter your age: "))
hobby = input("Enter your hobby: ")

generate_message(name, age, hobby)
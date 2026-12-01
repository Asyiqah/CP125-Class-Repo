def calculate_fare(distance):
    base_fare = 3.00
    rate_per_km = 0.80
    return base_fare + rate_per_km * distance

# Now the fare is worked out in one place and reused
print(f"Trip 1 (5 km): RM{calculate_fare(5):.2f}")
print(f"Trip 2 (12 km): RM{calculate_fare(12):.2f}")
print(f"Trip 3 (8 km): RM{calculate_fare(8):.2f}")



def process_student():
    # Responsibility 1: Getting input
    name = input("Enter student name: ")
    score = int(input("Enter score: "))

    # Responsibility 2: Making decision
    if score >= 50:
        status = "Pass"
    else:
        status = "Fail"

    # Responsibility 3: Displaying output
    print(f"Student: {name}")
    print(f"Score: {score}")
    print(f"Status: {status}")

# Run the function
process_student()



def get_name():
    return input("Enter student name: ")


def get_score():
    return int(input("Enter score: "))


def determine_status(score):
    if score >= 50:
        return "Pass"
    else:
        return "Fail"


def display_results(name, score, status):
    print(f"Student: {name}")
    print(f"Score: {score}")
    print(f"Status: {status}")

name = get_name()
score = get_score()
status = determine_status(score)
display_results(name, score, status)





def make_report(score, full_marks):
    percentage = calculate_percentage(score, full_marks)
    grade = get_grade(percentage)
    return get_comment(grade)


def calculate_percentage(score, full_marks):
    return score / full_marks * 100


def get_grade(percentage):
    if percentage >= 80:
        return "A"
    elif percentage >= 65:
        return "B"
    elif percentage >= 50:
        return "C"
    else:
        return "F"


def get_comment(grade):
    if grade == "A":
        return "Excellent"
    elif grade == "B":
        return "Good"
    elif grade == "C":
        return "Pass"
    else:
        return "Try again"


print(make_report(42, 50))
print(make_report(30, 50))
def calculate_grade(score):
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    else:
        return "F"

def show_result(name, score):
    grade = calculate_grade(score)
    print(name, "scored", score, "and got grade", grade)

show_result("Chanseyhak", 92)
show_result("Dara", 75)
show_result("Sokha", 55)
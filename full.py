def get_score():
    score = int(input("Enter your score: "))
    return score
  
def get_grade(score):
    if score >= 70:
        grade = "A"
    elif score >= 60:
        grade = "B"
    elif score >= 50:
        grade = "C"
    elif score >= 40:
        grade = "D"
    else:
        grade = "F"
    
    return grade
    
def display_result(score, grade):
    print(f"Score: {score}")
    print(f"Grade: {grade}")
    
def main():
    score = get_score()
    grade = get_grade(score)
    display_result(score, grade)

main()

student_scores={
    "lara":100,
    "huma":75,
    "aesha":83,
    "advait":59
    
}

student_grades={}
for student in student_scores:
     score=student_scores[student]
     
     if score >= 91:
         student_grades[student]="Outstanding"
     elif score>= 81:
        student_grades[student]="Exceeds Expectations"
     elif score>= 71:
        student_grades[student]='Acceptable'
     else:
        student_grades[student]="Fail"

print(student_grades)    
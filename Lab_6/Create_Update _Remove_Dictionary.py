student = {"name": "Amina", "age": 20, "score": 78}
student["score"]=85
student["major"]= "AMDS"
removed_age=student.pop("age")
updated_student = student

print("Updated_student: ", updated_student)
print("Removed age:", removed_age)
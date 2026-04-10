exam_points = {
  "Mariusz":30,
  "Mateusz":55,
  "Marta":76,
  "Roman":30,
  "Arleta":59,
  "Adrian": 96,
  "Monika":91,
  "Andrzej":22,
  "Krzysztof":83,
  "Krystyna":93,
  "Piotr":44,
  "Dawid":10,
  "Agnieszka":15
}

failed_students = []
top_students = []
best_student = ("",0)
for student, points in exam_points.items():
    if points < 45:
        failed_students.append(student)
    if points > 91:
        top_students.append(student)
    if points > best_student[1]:
        best_student = (student, points)

# print("Failed students:", failed_students)
# print("Top students:", top_students)
# print("Best student:", best_student[0], "with", best_student[1], "points")




names = ['Paweł', 'Kewin', 'Ireneusz', 'Bolesław', 'Mateusz', 'Edward', 'Piotr', 'Jan', 'Denis', 'Amir',
'Igor', 'Borys', 'Robert', 'Ariel', 'Kuba', 'Rafał', 'Mateusz', 'Emanuel', 'Alfred', 'Artur', 'Jakub',
'Ludwik', 'Bolesław', 'Remigiusz', 'Martin', 'Dobromił', 'Mariusz', 'Amadeusz', 'Łukasz', 'Bolesław', 'Amir',
'Artur', 'Albert', 'Olgierd', 'Alek', 'Kordian', 'Julian', 'Anastazy', 'Emanuel', 'Józef']

name_dict = {}
for name in names:
    first_letter = name[0]
    if first_letter not in name_dict:
        name_dict[first_letter] = []
    name_dict[first_letter].append(name)



for name in names:
  v = name_dict.setdefault(name[0],set())
  name_dict[name[0]] = v

# print(name_dict)


num = 30
fibonacci = []


n = 1
while len(fibonacci)<num:
  if n == 1 or n == 2:
    fibonacci.append(1)
  else:
    fibonacci.append(sum(fibonacci[-2:]))
  n = n + 1


# print(fibonacci)  

a = 1
b = -2
c = -5

def equation(a,b,c):
  delta = b**2 - 4*a*c
  if delta < 0:
    return "Brak rozwiązań"
  elif delta == 0:
    x0 = -b / (2*a)
    return x0
  else:
    x1 = (-b - delta**(0.5)) / (2*a)
    x2 = (-b + delta**(0.5)) / (2*a)
    return x1,x2

print(equation(a,b,c))
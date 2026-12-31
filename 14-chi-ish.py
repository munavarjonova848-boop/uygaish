grades = [4, 5, 3, 5, 2, 4, 5, 3, 4, 5]
grades.extend([4, 2, 3])
count = grades.count(5)
print("5 bahosi soni:", count)
new_grades = grades.remove(2)
grades.sort()
print(grades)
grades.sort(reverse=True)
print(grades)
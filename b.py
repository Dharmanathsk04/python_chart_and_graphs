import matplotlib.pyplot as plt

students = ['A', 'B', 'C', 'D', 'E']
marks = [85, 90, 78, 88, 92]

plt.bar(students, marks, color='green')
plt.title("Students vs Marks")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.show()

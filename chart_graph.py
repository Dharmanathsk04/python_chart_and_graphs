import matplotlib.pyplot as plt
import numpy as np


x = [1, 2, 3, 4, 5]
y = [10, 20, 25, 30, 40]
plt.figure(figsize=(10, 8))
plt.subplot(2, 3, 1)
plt.plot(x, y, color='blue', marker='o')
plt.title("Line Plot")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")


x1 = [5, 10, 15, 20, 25]
y1 = [2, 4, 5, 7, 11]
plt.subplot(2, 3, 2)
plt.scatter(x1, y1, color='red')
plt.title("Scatter Plot")


students = ['A', 'B', 'C', 'D', 'E']
marks = [85, 90, 78, 88, 92]
plt.subplot(2, 3, 3)
plt.bar(students, marks, color='green')
plt.title("Bar Graph")
plt.xlabel("Students")
plt.ylabel("Marks")


subjects = ['Math', 'Science', 'English', 'History']
scores = [85, 90, 80, 70]
plt.subplot(2, 3, 4)
plt.pie(scores, labels=subjects, autopct='%1.1f%%', startangle=90)
plt.title("Pie Chart")


data = [55, 60, 65, 70, 70, 75, 80, 85, 85, 90, 95, 95, 100]
plt.subplot(2, 3, 5)
plt.hist(data, bins=5, color='orange', edgecolor='black')
plt.title("Histogram")
plt.xlabel("Value Range")
plt.ylabel("Frequency")


x2 = np.linspace(0, 10, 100)
y2 = np.sin(x2)
plt.subplot(2, 3, 6)
plt.plot(x2, y2, color='purple')
plt.title("Sine Wave Plot")

plt.tight_layout()
plt.show()

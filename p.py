import matplotlib.pyplot as plt

subjects = ['Math', 'Science', 'English', 'History']
marks = [85, 90, 80, 70]

plt.pie(marks, labels=subjects, autopct='%1.1f%%', startangle=90)
plt.title("Marks Distribution")
plt.show()

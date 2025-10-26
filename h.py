import matplotlib.pyplot as plt

marks = [55, 60, 65, 70, 70, 75, 80, 85, 85, 90, 95, 95, 100]

plt.hist(marks, bins=5, color='skyblue', edgecolor='black')
plt.title("Histogram of Marks")
plt.xlabel("Marks Range")
plt.ylabel("Number of Students")
plt.show()

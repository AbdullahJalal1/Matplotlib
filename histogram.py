import matplotlib.pyplot as plt

scores = [56, 67, 45, 77, 89, 90, 62, 71, 84, 75, 55, 60]

plt.hist(scores, bins=5, color='green', edgecolor='black')#edge is the graphs outline , # bins is the total bars
plt.title("Histogram of Exam Scores")
plt.xlabel("Score Ranges")
plt.ylabel("Number of Students")
plt.show()

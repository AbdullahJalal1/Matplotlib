
import matplotlib.pyplot as plt
Genres = ['Fiction', 'Non-fiction', 'Sci-Fi', 'Mystery']
Sales = [120, 80, 90, 60]
plt.pie(Sales,labels=Genres,autopct="%1.1f%%")
plt.title("Pie Chart")
plt.axis("equal")
plt.show()
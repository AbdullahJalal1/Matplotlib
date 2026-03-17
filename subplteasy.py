import matplotlib.pyplot as plt
x=[1,2,3,4,5]
y=[10,20,30,40,50]

plt.subplot(1,2,1)   # 1 row, 2 columns → use position 1
plt.plot(x,y)
plt.title("Line Chart")

plt.subplot(1,2,2)   # 1 row, 2 columns → use position 2
plt.scatter(x,y)
plt.title("Scatter Plot")


plt.tight_layout()
plt.show()

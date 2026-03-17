import matplotlib.pyplot as plt
x = [1, 2, 3, 4, 5]
y1 = [2, 4, 6, 8, 10]
y2 = [1, 3, 5, 7, 9]
plt.plot(x,y1,color="Blue",label="y1")
plt.plot(x,y2,color="Red",label="y2")
plt.grid()
plt.legend()
plt.show()
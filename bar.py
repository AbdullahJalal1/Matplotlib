import matplotlib.pyplot as plt
Products = ['A', 'B', 'C', 'D']
Sales = [100, 150, 90, 120]
plt.barh(Products,Sales,color="Red")
plt.xlabel("Prodcuts")
plt.ylabel("Sales")
plt.grid(color="grey")
plt.show()

#if we need horizontal bars
#then plt.barh()

#for vertical bars
#plt.bar()

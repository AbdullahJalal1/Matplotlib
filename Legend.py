import matplotlib.pyplot as plt
Names=["Abdullah","Jalal"]
Age=[19,57]
plt.plot(Names,Age,label="Age Graph")
plt.legend(loc="upper left",fontsize=15)
#legend() adds a box that shows labels for each plot element, helping explain colors, lines, or markers.
#You can Customize it by changing its fonts and location 
plt.show()


import matplotlib.pyplot as plt
x=[1,2,3,4,5]
y=[201,202,203,204,205]
plt.plot(x,y)
plt.savefig("MyFigure.jpeg",dpi=300,bbox_inches="tight")#Dpi=Resolution, Saving Picture 
plt.show()
# Must add extension to save specific image
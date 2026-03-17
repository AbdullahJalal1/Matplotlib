import matplotlib.pyplot as plt
x=[1,2,3,4]
y=[10,20,10,40]
plt.plot(x,y)
plt.xticks([1,2,3,4],["M1","M2","M3","M4"])
plt.yticks([10,20,30,40],["T1","T2","T3","T4"])
#Ticks are marks on the axes that show where labels appear, helping to read the scale of the plot.
plt.show()

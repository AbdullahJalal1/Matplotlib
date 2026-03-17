import matplotlib.pyplot as plt
Days = [1,2,3,4,5,6,7]
Temperatures = [22, 21, 23, 24, 25, 26, 24]
plt.plot(Days,Temperatures,color="Blue",linewidth=2.5,linestyle="--",marker="o",label="Temperature")
plt.xlabel("Days")
plt.ylabel("Temperature")
plt.legend()
plt.grid(linewidth=2,linestyle="-",color="Grey")
plt.xlim(1,7)
plt.xticks([1,2,3,4,5,6,7],["Mon","Tue","Wed","Thurs","Fri","Sat","Sun"])
plt.ylim(20,27)
plt.yticks([21,22,23,24,25,26],["21°","22°","23°","24°","25°","26°"])
plt
plt.tight_layout()
plt.show()
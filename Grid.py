import matplotlib.pyplot as plt
x=["Gas","Maintenance","Rent","Electricity","Groceries"]
y=[6000,7500,49000,8000,17500]
graph=plt.plot(x,y,color="Red",marker="o",linestyle="-",linewidth=3)#Customization in Line Plotting
graph=plt.grid(color="Grey",linewidth=1.5,linestyle="--",)
# The plt.grid() function adds gridlines to the plot background to improve 
# readability and visual alignment of the data with the axis ticks.
graph=plt.show()
#You can customize Grid by:
'''plt.grid(
    color='gray',       # gridline color
    linestyle='--',     # solid '-', dashed '--', dotted ':', etc.
    linewidth=0.5,      # thickness of gridlines
    alpha=0.7,          # transparency
    axis='both'         # 'x', 'y', or 'both'
)'''

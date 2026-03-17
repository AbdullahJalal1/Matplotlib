import matplotlib.pyplot as plt

fig, axes = plt.subplots(2, 2)  # 2 rows, 2 columns

axes[0,0].plot([1,2,3], [1,4,9])
axes[0,0].set_title("Top Left")

axes[0,1].plot([1,2,3], [1,2,3])
axes[0,1].set_title("Top Right")

axes[1,0].bar([1,2,3], [3,2,1])
axes[1,0].set_title("Bottom Left")

axes[1,1].scatter([1,2,3], [3,2,1])
axes[1,1].set_title("Bottom Right")

plt.tight_layout()  # Prevent overlap
plt.show()

import matplotlib.pyplot as plt
import numpy as np

# 1. Define your data
labels = ['AVERAGE', 'MAX', 'SUM', 'CLUSTERING']
og_means = [75.6, 76.4, 72, 82.8]
new_means = [75.6, 75.7, 73.9, 81.2]

# 2. Set the position of the bars on the x-axis and the bar width
x = np.arange(len(labels))  # the label locations (e.g., [0, 1, 2, 3, 4])
width = 0.35  # the width of the bars

# 3. Create the plot and plot the bars
fig, ax = plt.subplots()
# Position the first set of bars slightly to the left of the center
rects1 = ax.bar(x - width/2, og_means, width, label='Original')
# Position the second set of bars slightly to the right of the center
rects2 = ax.bar(x + width/2, new_means, width, label='Reproduced')

# 4. Add labels, title, and custom x-axis ticks
ax.set_ylabel('AUC (%)')
ax.set_ylim([65,90])
ax.set_xticks(x)
ax.set_xticklabels(labels)
ax.legend()

# Optional: Add value labels on top of the bars
ax.bar_label(rects1, padding=3)
ax.bar_label(rects2, padding=3)

fig.tight_layout() # Adjust layout to prevent labels from being cut off

# 5. Display the chart
plt.savefig('fig3.png')
import matplotlib.pyplot as plt
import numpy as np


auc_rrwp = 100 * np.array([0.77328, 0.77011, 0.81534, 0.79432, 0.79598, 0.79798, 0.7226, 0.7156, 0.73913, 0.78182, 0.79992])
auc_identity = 100 * np.array([0.79789, 0.7532, 0.77586, 0.72055, 0.81172, 0.80435, 0.80912, 0.79233, 0.79274, 0.83099])
auc_none = 100 * np.array([0.78628, 0.73669, 0.74629, 0.79085, 0.77951, 0.77043, 0.85106, 0.7984, 0.81793, 0.80113, 0.77051])

data = [auc_rrwp, auc_identity, auc_none]

# Create a basic box plot
plt.boxplot(data, vert=True, patch_artist=True, tick_labels=['rrwp', 'identity', 'none']) # vert=True for vertical plots
plt.xlabel("Positional Encoding")
plt.ylabel("AUC (%)")
plt.grid(True)
plt.savefig('fig_pos_encode.png')
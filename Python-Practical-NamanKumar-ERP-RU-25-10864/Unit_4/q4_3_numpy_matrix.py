# Name: Naman Kumar
# Roll Number: ERP-RU-25-10864
# Unit: 4
# Question: 4.3 - NumPy Numerical Weather/Sales Matrix Analyzer

import numpy as np

np.random.seed(42)
raw_data = np.random.randint(100, 1000, size=120).astype(float)

# Reshape to (30 days, 4 stores) and (3 ten-day periods, 10 days, 4 stores)
matrix = raw_data.reshape(30, 4)
weekly_view = raw_data.reshape(3, 10, 4)

# Inject two invalid values (-1) and replace with median of valid entries
matrix[5, 2] = -1
matrix[18, 0] = -1
valid_median = np.median(matrix[matrix >= 0])
matrix = np.where(matrix < 0, valid_median, matrix)

print("Store-wise Total Sales:", matrix.sum(axis=0))
print("Store-wise Mean Sales:", np.round(matrix.mean(axis=0), 2))
print("Store-wise Std Dev:", np.round(matrix.std(axis=0), 2))
print("Best Day Index per Store:", matrix.argmax(axis=0))
print("First 10-day Period Mean per Store:", np.round(weekly_view[0].mean(axis=0), 2))

# Outliers above 90th percentile
p90 = np.percentile(matrix, 90)
print(f"90th Percentile: {p90:.2f} | Outliers Count: {np.sum(matrix > p90)}")

# Broadcasting: percentage share of each store per day
daily_totals = matrix.sum(axis=1, keepdims=True)
pct_share = (matrix / daily_totals) * 100
print("Day 1 Percentage Share per Store:", np.round(pct_share[0], 2))

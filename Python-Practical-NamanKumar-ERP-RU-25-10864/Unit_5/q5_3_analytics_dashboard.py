# Name: Naman Kumar
# Roll Number: ERP-RU-25-10864
# Unit: 5
# Question: 5.3 - Executive Business Analytics Dashboard

import matplotlib.pyplot as plt
import numpy as np

months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
revenue = np.array([120, 135, 150, 142, 165, 180, 175, 190, 210, 205, 225, 250])
expenses = np.array([80, 88, 95, 92, 100, 110, 108, 115, 122, 120, 130, 140])
profit = revenue - expenses
ad_spend = np.array([10, 12, 15, 14, 18, 20, 19, 22, 25, 24, 28, 32])

categories = ["Electronics", "Clothing", "Home", "Books", "Sports"]
cat_sales = [450, 320, 280, 150, 210]

np.random.seed(10)
order_values = np.random.normal(loc=1500, scale=400, size=200)

fig, axes = plt.subplots(2, 2, figsize=(12, 8))
fig.suptitle("Executive Business Analytics Dashboard (2026)", fontsize=15, fontweight="bold")

# 1. Line Plot
axes[0, 0].plot(months, revenue, marker="o", label="Revenue", color="tab:blue")
axes[0, 0].plot(months, expenses, marker="s", label="Expenses", color="tab:red")
axes[0, 0].set_title("Monthly Revenue vs Expenses")
axes[0, 0].set_ylabel("Amount (in Rs. Thousands)")
axes[0, 0].legend()
axes[0, 0].grid(True, linestyle="--", alpha=0.6)

# 2. Scatter Plot
axes[0, 1].scatter(ad_spend, profit, color="tab:green", s=70, edgecolor="black")
axes[0, 1].set_title("Ad Spend vs Profit")
axes[0, 1].set_xlabel("Ad Spend (Rs. Thousands)")
axes[0, 1].set_ylabel("Profit (Rs. Thousands)")
axes[0, 1].grid(True, linestyle="--", alpha=0.6)

# 3. Bar Chart
axes[1, 0].bar(categories, cat_sales, color=["#4C72B0", "#55A868", "#C44E52", "#8172B2", "#CCB974"])
axes[1, 0].set_title("Category-Wise Sales")
axes[1, 0].set_ylabel("Sales (Rs. Thousands)")
axes[1, 0].grid(axis="y", linestyle="--", alpha=0.6)

# 4. Histogram
axes[1, 1].hist(order_values, bins=15, color="tab:orange", edgecolor="black", alpha=0.8)
axes[1, 1].set_title("Order-Value Distribution")
axes[1, 1].set_xlabel("Order Value (Rs.)")
axes[1, 1].set_ylabel("Frequency")
axes[1, 1].grid(axis="y", linestyle="--", alpha=0.6)

plt.tight_layout(rect=[0, 0, 1, 0.95])
plt.savefig("dashboard.png", dpi=150)
print("Dashboard saved as dashboard.png")

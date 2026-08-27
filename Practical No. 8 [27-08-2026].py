# Step 1: Import libraries
import seaborn as sns
import matplotlib.pyplot as plt

# Step 2: Load dataset
tips = sns.load_dataset("tips") # Small built-in dataset in Seaborn
print(tips.head()) # Show first 5 rows to verify it loaded correctly

# Step 3: Create a scatter plot
sns.scatterplot(x="total_bill", y="tip", data=tips)

# Step 4: Show the plot with a title
plt.title("Restaurant Bill vs Tip")
plt.show()

# Enhanced scatter plot with color grouping based on 'time' (Lunch vs Dinner)
sns.scatterplot(x="total_bill", y="tip", hue="time", style="time", data=tips)

plt.title("Restaurant Bill vs Tip (Grouped by Time)")
plt.show()

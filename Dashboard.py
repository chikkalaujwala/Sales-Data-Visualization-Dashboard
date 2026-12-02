import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

#load the dataset
df = pd.read_csv("sales_dashboard_data.csv")

#convert date column into datetime format
df["Date"] = pd.to_datetime(df["Date"])

#Dispaly basic information
print("First Five Records")
print(df.head())

print("\n DATASET INFORMATION")
print(df.info())

print("\n DATASET SUMMARY")
print(df.describe())

print("\n MISSING VALUES")
print(df.isnull().sum())


# Set visualization style
sns.set_theme(style="whitegrid")

# Create a 2x2 dashboard layout
fig, axes = plt.subplots(2, 2, figsize=(14, 9))

fig.suptitle(
    "Sales Performance Dashboard",
    fontsize=18,
    fontweight="bold"
)

# 1. Bar Chart - Sales by Category
category_sales = df.groupby("Category")["Sales"].sum()

axes[0, 0].bar(
    category_sales.index,
    category_sales.values
)

axes[0, 0].set_title("Sales by Category")
axes[0, 0].set_xlabel("Category")
axes[0, 0].set_ylabel("Total Sales")


# 2. Line Chart - Monthly Sales Trend
monthly_sales = df.groupby(
    df["Date"].dt.to_period("M")
)["Sales"].sum()

axes[0, 1].plot(
    monthly_sales.index.astype(str),
    monthly_sales.values,
    marker="o"
)

axes[0, 1].set_title("Monthly Sales Trend")
axes[0, 1].set_xlabel("Month")
axes[0, 1].set_ylabel("Total Sales")
axes[0, 1].tick_params(axis="x", rotation=45)


# 3. Scatter Plot - Quantity vs Sales
sns.scatterplot(
    data=df,
    x="Quantity",
    y="Sales",
    hue="Category",
    ax=axes[1, 0]
)

axes[1, 0].set_title("Quantity vs Sales")


# 4. Pie Chart - Sales by Region
region_sales = df.groupby("Region")["Sales"].sum()

axes[1, 1].pie(
    region_sales.values,
    labels=region_sales.index,
    autopct="%1.1f%%",
    startangle=90
)

axes[1, 1].set_title("Regional Sales Distribution")


# Arrange dashboard neatly
plt.tight_layout()

# Save dashboard image
plt.savefig(
    "sales_dashboard.png",
    dpi=300,
    bbox_inches="tight"
)

# Display dashboard
plt.show()

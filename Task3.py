import pandas as pd
import matplotlib.pyplot as plt
import plotly.express as px

print("=" * 70)
print("TASK 3 : DEEP DIVE ANALYSIS & INTERACTIVE DASHBOARDING")
print("=" * 70)


#LOAD DATASET

df = pd.read_csv("Superstore data.csv")
print("\nDataset Loaded Successfully!")


#CORE KPI METRICS

total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()
total_orders = len(df)

avg_order_value = total_sales / total_orders
profit_margin = (total_profit / total_sales) * 100

print("\nCORE KPI METRICS")
print("-" * 50)

print("Total Sales :", round(total_sales, 2))
print("Total Profit :", round(total_profit, 2))
print("Total Orders :", total_orders)
print("Average Order Value :", round(avg_order_value, 2))
print("Profit Margin (%) :", round(profit_margin, 2))

#REGION SALES

region_sales = df.groupby("Region")["Sales"].sum()

plt.figure(figsize=(8,5))
region_sales.plot(kind="bar")
plt.title("Region Wise Sales")
plt.xlabel("Region")
plt.ylabel("Sales")
plt.tight_layout()
plt.show()

#CATEGORY SALES

category_sales = df.groupby("Category")["Sales"].sum()

plt.figure(figsize=(8,5))
category_sales.plot(kind="bar")
plt.title("Category Wise Sales")
plt.xlabel("Category")
plt.ylabel("Sales")
plt.tight_layout()
plt.show()


#CATEGORY PROFIT

category_profit = df.groupby("Category")["Profit"].sum()

plt.figure(figsize=(8,5))
category_profit.plot(kind="bar")
plt.title("Category Wise Profit")
plt.xlabel("Category")
plt.ylabel("Profit")
plt.tight_layout()
plt.show()

#SEGMENT SALES

segment_sales = df.groupby("Segment")["Sales"].sum()

plt.figure(figsize=(8,5))
segment_sales.plot(kind="bar")
plt.title("Segment Wise Sales")
plt.xlabel("Segment")
plt.ylabel("Sales")
plt.tight_layout()
plt.show()

#TOP 10 STATES

top_states = (
df.groupby("State")["Sales"]
.sum()
.sort_values(ascending=False)
.head(10)
)

plt.figure(figsize=(10,5))
top_states.plot(kind="bar")
plt.title("Top 10 States By Sales")
plt.xlabel("State")
plt.ylabel("Sales")
plt.tight_layout()
plt.show()

#SALES VS PROFIT

plt.figure(figsize=(8,5))
plt.scatter(df["Sales"], df["Profit"])
plt.title("Sales vs Profit")
plt.xlabel("Sales")
plt.ylabel("Profit")
plt.grid(True)
plt.show()

#DEEP DIVE ANALYSIS

print("\nDEEP DIVE ANALYSIS")
print("-" * 50)

segment_profit = df.groupby("Segment")["Profit"].sum()

print("\nSales By Segment")
print(segment_sales)

print("\nProfit By Segment")
print(segment_profit)

best_segment_sales = segment_sales.idxmax()
best_segment_profit = segment_profit.idxmax()

print("\nBest Sales Segment :", best_segment_sales)
print("Best Profit Segment :", best_segment_profit)

#INTERACTIVE DASHBOARD 1

fig1 = px.bar(
df.groupby("Region")["Sales"].sum().reset_index(),
x="Region",
y="Sales",
title="Interactive Region Wise Sales Dashboard",
text_auto=True
)

fig1.show()

#INTERACTIVE DASHBOARD 2

fig2 = px.bar(
df.groupby("Category")["Sales"].sum().reset_index(),
x="Category",
y="Sales",
color="Category",
title="Interactive Category Wise Sales Dashboard",
text_auto=True
)

fig2.show()

#INTERACTIVE DASHBOARD 3
fig3 = px.pie(
df.groupby("Segment")["Sales"].sum().reset_index(),
names="Segment",
values="Sales",
title="Interactive Segment Sales Dashboard"
)

fig3.show()

#INTERACTIVE DASHBOARD 4

fig4 = px.scatter(
df,
x="Sales",
y="Profit",
color="Category",
hover_data=["State"],
title="Interactive Sales vs Profit Dashboard"
)

fig4.show()

#BUSINESS INSIGHTS

best_region = region_sales.idxmax()
best_category = category_sales.idxmax()

print("\nBUSINESS INSIGHTS")
print("-" * 50)

print("Best Performing Region :", best_region)
print("Best Performing Category :", best_category)
print("Best Sales Segment :", best_segment_sales)
print("Best Profit Segment :", best_segment_profit)

print("\nDashboard Generated Successfully!")
print("Deep Dive Analysis Completed!")
print("Task 3 Completed Successfully!")
print("=" * 70)
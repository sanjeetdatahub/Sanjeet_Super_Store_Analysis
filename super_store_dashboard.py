# ================= DASHBOARD ================= #

import matplotlib.pyplot as plt
import seaborn as sns

sns.set_style("whitegrid")

# ---------------- KPI VALUES ---------------- #

total_sales = Orders['sales'].sum()

total_profit = Orders['profit'].sum()

total_quantity = Orders['quantity'].sum()

total_products = Orders['product_id'].nunique()

# ---------------- DATA PREPARATION ---------------- #

# Top 10 Cities
top_city = city_details.sort_values(
    by='sales',
    ascending=False
).head(10)

# Region Sales
region_sales = Orders.groupby('region')['sales'].sum()

# Category Sales
category_sales = Orders.groupby(
    'category',
    as_index=False
)['sales'].sum()

# Sub Category Sales
sub_category_sales = Orders.groupby(
    'sub_category',
    as_index=False
)['sales'].sum().sort_values(
    by='sales',
    ascending=True
)

# ---------------- FIGURE ---------------- #

fig = plt.figure(figsize=(20, 14))

# Dashboard Title
fig.suptitle(
    'SUPER STORE SALES DASHBOARD',
    fontsize=24,
    fontweight='bold'
)

# ================= KPI CARDS ================= #

# Total Sales
plt.subplot(3, 4, 1)

plt.text(
    0.5,
    0.5,
    f'Total Sales\n\n{total_sales:,.0f}',
    ha='center',
    va='center',
    fontsize=18,
    fontweight='bold'
)

plt.axis('off')

# Total Profit
plt.subplot(3, 4, 2)

plt.text(
    0.5,
    0.5,
    f'Total Profit\n\n{total_profit:,.0f}',
    ha='center',
    va='center',
    fontsize=18,
    fontweight='bold'
)

plt.axis('off')

# Total Quantity
plt.subplot(3, 4, 3)

plt.text(
    0.5,
    0.5,
    f'Total Quantity\n\n{total_quantity:,}',
    ha='center',
    va='center',
    fontsize=18,
    fontweight='bold'
)

plt.axis('off')

# Total Products
plt.subplot(3, 4, 4)

plt.text(
    0.5,
    0.5,
    f'Total Products\n\n{total_products:,}',
    ha='center',
    va='center',
    fontsize=18,
    fontweight='bold'
)

plt.axis('off')

# ================= TOP 10 CITY SALES ================= #

plt.subplot(3, 1, 2)

ax1 = sns.barplot(
    data=top_city,
    x='city',
    y='sales',
    palette='viridis'
)

# Labels
for i in ax1.containers:
    ax1.bar_label(i, fmt='{:,.0f}')

plt.title('Top 10 Cities by Sales')

plt.xlabel('City')

plt.ylabel('Sales')

plt.xticks(rotation=45)

# ================= PIE CHART ================= #

plt.subplot(3, 3, 7)

labels = []

for region, value in zip(region_sales.index, region_sales):

    percentage = (value / region_sales.sum()) * 100

    labels.append(f'{region}\n{percentage:.1f}%')

colors = sns.color_palette(
    'viridis',
    len(region_sales)
)

plt.pie(
    region_sales,

    labels=labels,

    colors=colors,

    wedgeprops={'width': 0.4},

    startangle=90
)

plt.title('Region Wise Sales')

# ================= CATEGORY SALES ================= #

plt.subplot(3, 3, 8)

ax2 = sns.barplot(
    data=category_sales,
    x='category',
    y='sales',
    palette='viridis'
)

# Labels
for i in ax2.containers:
    ax2.bar_label(i, fmt='{:,.0f}')

plt.title('Category Wise Sales')

plt.xlabel('Category')

plt.ylabel('Sales')

# ================= SUB CATEGORY SALES ================= #

plt.subplot(3, 3, 9)

ax3 = sns.barplot(
    data=sub_category_sales,
    y='sub_category',
    x='sales',
    palette='viridis'
)

# Labels
for i in ax3.containers:
    ax3.bar_label(i, fmt='{:,.0f}')

plt.title('Sub Category Wise Sales')

plt.xlabel('Sales')

plt.ylabel('Sub Category')

# ---------------- FINAL LAYOUT ---------------- #

plt.tight_layout()

plt.show()
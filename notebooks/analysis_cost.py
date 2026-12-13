
# general
import pandas as pd

#for plotting
import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib.colors import LinearSegmentedColormap, Normalize


#import dataset
dataset = pd.read_csv('Data/gas_mpg.csv')

# ------------------------------------
# how much does it cost per month to refuel

# Identify and convert the date column and sort
dataset['Date'] = pd.to_datetime(dataset['Date'])
dataset = dataset.sort_values(by='Date').reset_index(drop=True)

dataset['YearMonth_Period'] = dataset['Date'].dt.to_period('M')
dataset['YearMonth_Str'] = dataset['Date'].dt.strftime('%b %Y')
monthly_gas = (
    dataset.groupby(['YearMonth_Period', 'YearMonth_Str'])['Total_Price']
    .agg(Total_Gas_Cost='sum', Refill_Count='count', Avg_Cost_Per_Refill='mean')
    .reset_index()
    .sort_values(by='YearMonth_Period')
)


print("--- Monthly Gas Spending Summary ---")
print(monthly_gas[['YearMonth_Str', 'Total_Gas_Cost', 'Refill_Count', 'Avg_Cost_Per_Refill']].to_string(index=False))

overall_avg_monthly = monthly_gas['Total_Gas_Cost'].mean()
print(f"\nAverage Monthly Gas Expenditure: ${overall_avg_monthly:.2f}")

# Seaborn Visualization: Monthly Gas Expenditure
plt.style.use('ggplot')
fig, ax = plt.subplots(figsize=(10, 5), dpi=150)

# Bar plot of monthly total spend
sns.barplot(
    data=monthly_gas,
    x='YearMonth_Str',
    y='Total_Gas_Cost',
    ax=ax
)

# plot shifts from blue to orange by total monthly cost
price_cmap = LinearSegmentedColormap.from_list(
    'blue_to_orange', ['#2166ac', '#f28e2b']
)
cost_norm = Normalize(
    vmin=monthly_gas['Total_Gas_Cost'].min(),
    vmax=monthly_gas['Total_Gas_Cost'].max()
)
for bar, cost in zip(ax.patches, monthly_gas['Total_Gas_Cost']):
    bar.set_facecolor(price_cmap(cost_norm(cost)))
    
# Add text labels on top center of each bar (always above the bar)
for p in ax.patches:
    height = p.get_height()
    if pd.notna(height) and height > 0:
        ax.annotate(
            f'${height:.2f}',
            (p.get_x() + p.get_width() / 2., height),
            ha='center',
            va='bottom',
            xytext=(0, 5),
            textcoords='offset points',
            fontsize=9.5,
            fontweight='bold',
            zorder=5
        )

# Formatting
ax.set_title('Total Monthly Gas Spendings', fontsize=14, fontweight='bold', pad=15, loc='left', color='#2c3e50')
ax.set_xlabel('Month', fontsize=11, labelpad=10)
ax.set_ylabel('Total Cost ($)', fontsize=11, labelpad=10)
ax.set_ylim(top=monthly_gas['Total_Gas_Cost'].max() * 1.15)
plt.xticks(rotation=45, ha='right')

plt.tight_layout()
plt.show()

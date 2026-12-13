
# general
import pandas as pd

#for plotting
import matplotlib.pyplot as plt
import seaborn as sns


#import dataset
dataset = pd.read_csv('Data/gas_mpg.csv')
#---------------------------------------------
# where should I be filling up? Seaborn plotting gas station and Price_per_Gal

# Identify and convert the date column
date_col = dataset.columns[0]  # Grab the first column name 
dataset[date_col] = pd.to_datetime(dataset[date_col])

# Sort by date
dataset = dataset.sort_values(by=date_col).reset_index(drop=True)



# 1. Identify the gas station column name (adjust string if your column is named differently)
station_col = 'Gas_Station' if 'Gas_Station' in dataset.columns else dataset.columns[1]

# 2. Calculate average price per station to sort them from cheapest to most expensive
station_order = (
    dataset.groupby(station_col)['Price_per_Gal']
    .mean()
    .sort_values()
    .index
)

# 3. Apply ggplot style for clean presentation
plt.style.use('ggplot')
fig, ax = plt.subplots(figsize=(10, 6), dpi=150)

# 4. Create Seaborn Barplot showing mean price with confidence intervals/error bars
sns.barplot(
    data=dataset,
    x='Price_per_Gal',
    y=station_col,
    order=station_order,
    edgecolor='none',
    ax=ax
)

ax.set_title('Average Fuel Price by Gas Station', fontsize=15, fontweight='bold', pad=15, loc='left', color='#2c3e50')
ax.set_xlabel('Price per Gallon ($)', fontsize=11, labelpad=10, color='#34495e')
ax.set_ylabel('Gas Station', fontsize=11, labelpad=10, color='#34495e')

for p in ax.patches:
    width = p.get_width()
    if pd.notna(width) and width > 0:
        ax.annotate(
            f'${width:.2f}',
            (width, p.get_y() + p.get_height() / 2.),
            ha='center', 
            va='bottom',
            xytext=(0, 5), # shift up y axis
            textcoords='offset points',
            fontsize=9.5,
            fontweight='bold',
            color='#2c3e50'
        )
        
# Adjust x-axis limit slightly to accommodate bar labels
min_price = dataset['Price_per_Gal'].min()
max_price = dataset['Price_per_Gal'].max()
ax.set_xlim(left=min_price * 0.95, right=max_price * 1.08)


plt.tight_layout()
plt.show()

# general
import pandas as pd

#for plotting
import matplotlib.pyplot as plt
import seaborn as sns


#import dataset
dataset = pd.read_csv('Data/gas_mpg.csv')

# ------------------------------------
# how is my total range over time (note that there is missing data) - cannot use seaborn here as it auto drops NaN values

# Identify and convert the date column and sort
dataset['Date'] = pd.to_datetime(dataset['Date'])
dataset = dataset.sort_values(by='Date').reset_index(drop=True)

# Plot only refills with a recorded range and more than 12 gallons
range_data = dataset.dropna(subset=['Range'])
range_data = range_data[range_data['Total_Gallons'] > 12].copy()
range_data['Refill_Number'] = range(range_data.shape[0])


#plotting
plt.style.use('ggplot')

fig, ax = plt.subplots(figsize=(12, 6), dpi=150)


# Add vertical reference lines for every date entry
for refill_number in range_data['Refill_Number']:
    ax.axvline(x=refill_number, color='#d3d3d3',
               linestyle=':', linewidth=1.2, zorder=1)
    
# Plot line with explicit NaN breaks
ax.plot(
     range_data['Refill_Number'].to_numpy(),
    range_data['Range'].to_numpy(),
    marker='o',
    markersize=8,
    markerfacecolor='#e74c3c',  # Vibrant red dot fill
    markeredgewidth=1.5,
    color='#2c3e50',            # Slate blue line
    linewidth=2.5,
    zorder=2,
    label='Recorded Range'
)


# Formatting X-Axis and Labels
ax.set_xticks(range_data['Refill_Number'])
ax.set_xticklabels(
    range_data['Date'].dt.strftime('%b %d, %Y'),
    rotation=45,
    ha='right'
)
ax.set_xlabel('Refill Date')

# Typography & Spacing
ax.set_title('Gas Tank Range Over Time', fontsize=16, fontweight='bold', pad=15, loc='left', color='#2c3e50')
ax.set_xlabel('Date of Refill', fontsize=11, labelpad=10, color='#34495e')
ax.set_ylabel('Total Range (Miles)', fontsize=11, labelpad=10, color='#34495e')

# Legend positioning outside or upper right
ax.legend(frameon=True, facecolor='white', edgecolor='none', fontsize=9.5, loc='upper right')

plt.tight_layout()
plt.show()

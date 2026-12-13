
# general
import pandas as pd

#for plotting
import matplotlib as mpl
import matplotlib.pyplot as plt
import seaborn as sns
# pip install numpy pandas seaborn

#import dataset
dataset = pd.read_csv('Data/gas_mpg.csv')
#---------------------------------------------
# how long do I have before I have to refill? by Date

# Identify and convert the date column and sort
dataset['Date'] = pd.to_datetime(dataset['Date'])
dataset = dataset.sort_values(by='Date').reset_index(drop=True)


# Calculate days elapsed since the previous refill
dataset['Days_Between_Refills'] = dataset['Date'].diff().dt.days

#  View statistics on how often you usually refill
avg_days_between = dataset['Days_Between_Refills'].mean()
median_days_between = dataset['Days_Between_Refills'].median()

print(f"Average time between refills: {avg_days_between:.1f} days")
print(f"Median time between refills: {median_days_between:.1f} days")

# Calculate expected next refill date from the most recent entry
last_refill_date = dataset['Date'].max()
next_refill_date = last_refill_date + pd.Timedelta(days=avg_days_between)
days_remaining_from_today = (next_refill_date - pd.Timestamp.now()).days

print(f"Last refill date: {last_refill_date.strftime('%Y-%m-%d')}")
print(f"Estimated next refill date: {next_refill_date.strftime('%Y-%m-%d')}")


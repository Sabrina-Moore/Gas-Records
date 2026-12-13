# Personl Car Gas Trends

# Summary
This project explores personal fuel purchase records to understand my car's refueling patterns, monthly gas spending, driving range, and differences in fuel prices by gas station. This project uses Python libraries for visualization and filtering for data exploration. In the future, I intend to automate this as a focused-batch pipeline for regular visualization creation. 

# Data
The source file is `Data/gas_mpg.csv`, where each row represents a fuel purchase and includes the `Date`, `Gas_Station`, `Price_per_Gal`, `Total_Price`, `Total_Gallons`, and `Range`. Some range values may be missing. 

# Files
- `notebooks/analysis_best_station.py` - Compares average price per gallon by gas station.
- `notebooks/analysis_cost.py` - Summarizes and plots total gas spending by month.
- `notebooks/analysis_range.py` - Plots recorded range by refill, using only rows with a range and more than 12 gallons purchased.
- `notebooks/analysis_refill_freq.py` - Calculates average and median days between refills and estimates the next refill date. Produces a summary instead of a visualization.
- main.py - A future script to eventually to automate a data pipeline for reporting. 

# Libraries
The analyses use Python with `pandas` for loading and processing data, `matplotlib` for plotting, and `seaborn` for statistical charts. 

# Data Exploration and Visualization
Each notebook file explores a different question:

1. how many days typically pass between refills?


2. how does my spending on gas change per month?

monthly total gas spending line chart. In the monthly spending chart, bar color changes from blue to orange with total monthly cost. 

3. which stations have lower average prices, and 

average price per gallon by station seaborn horizontal bar chart. 

4. what is my car's average range between fills?

The range column contains multiple null values. seaborn drops null values automatically, so I used pandas...
recorded range by refill line chart, with markers.
The range chart uses sequential refill positions and labels them with refill dates; it includes only records with a non-missing range and more than 12 gallons.

# Findings
Place visualizations and discussion here.

# Future Pipeline
`main.py` is a work in progress file for automating a reporting pipeline. The future version would consolidate the separate analyses, generate refreshed summaries and charts from the source data, and make the reporting process repeatable.


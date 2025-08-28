import pandas as pd  
import matplotlib.pyplot as plt  
import os
  
# Create list of file names in required order  
file_names = [f"3-3 fet 320-200 200-320-T={temp}.0 K-FET.csv" for temp in range(320, 190, -20)]  
file_names += [f"3-3 fet 320-200 200-320-T={temp}.0 K-FET1.csv" for temp in range(220, 330, 20)] 

# Start plotting  
result = pd.DataFrame() 
  
# Loop over files in required order  
for file_name in file_names:  
    # Check if file exists  
    if os.path.isfile(file_name):  
        # Load the spreadsheet  
        df = pd.read_csv(file_name)  
  
        # Filter the data  
        filtered_df = df[df['% ATTRIBUTES: {"Thickness":"1.0E-8 m"'] == '-5.0']  
  
        # Plot the data  
        result[file_name.split('.csv')[0]] = filtered_df.iloc[:, 3]  
  
# Create a list of values for the new column  
values = list(range(20, -61, -1)) + list(range(-60, 21, 1))  
  
# Add the new column at the beginning of the DataFrame  
result.insert(0, "Set SD Voltage [V] {Double}", values)  
  
# Save the resulting DataFrame to a new CSV file  
result.to_csv("1-3 fet lin result.csv", index=False) 
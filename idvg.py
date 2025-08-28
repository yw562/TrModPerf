import os
import pandas as pd

# Define the folder path containing the CSV files
folder_path = r'C:\Users\yw562\OneDrive - University of Cambridge\Data\lowt\20250207 1-2 pos'

# Iterate over the range of T values (200, 220, ..., 320)
for T in range(200, 321, 20):

    # Initialize an empty DataFrame to store the extracted data
    data = pd.DataFrame()
    
    # Iterate over the range of FET values (FET, FET1, ..., FET7)
    for i in range(8):
        # Construct the FET label
        fet_label = f'FET{i}' if i > 0 else 'FET'

        # Construct the filename based on T and FET
        filename = f'1-T={T}.0 K-{fet_label}.csv'
        file_path = os.path.join(folder_path, filename)
        
        # Check if the file exists
        if os.path.exists(file_path):
            # Read the CSV file
            df = pd.read_csv(file_path, header=None)
            df = df[df.iloc[:, 0] == '-60.0']
            # Extract the values from the column temp
            value = df.iloc[:, 3].to_list()  
            # Append the value to the list
            data[fet_label] = value
        else:
            assert False
            value = None

    data.to_csv(f'idvg T={T}.csv', index=False)
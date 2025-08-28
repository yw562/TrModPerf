import os
import pandas as pd

# Define the folder path containing the CSV files
folder_path = r'C:\Users\yw562\OneDrive - University of Cambridge\Data\lowt\20250207 1-2 pos'

# Iterate over the range of T values (200, 220, ..., 320)
for T in range(200, 321, 20):

    # Initialize an empty DataFrame to store the extracted data
    data = pd.DataFrame()
    
    # Iterate over the range of output values (Output, Output1)
    for i in range(2):
        # Construct the output label
        output_label = f'Output{i}' if i > 0 else 'Output'

        # Construct the filename based on T and output
        filename = f'1-T={T}.0 K-{output_label}.csv'
        file_path = os.path.join(folder_path, filename)
        
        # Check if the file exists
        if os.path.exists(file_path):
            # Read the CSV file
            df = pd.read_csv(file_path, header=None)

            df1 = df[df.iloc[:, 0] == '-10']
            value = df.iloc[:, 3].to_list()
            data[output_label + '-10'] = value

            df2 = df[df.iloc[:, 0] == '-30']
            value = df.iloc[:, 3].to_list()
            data[output_label + '-30'] = value

            df3 = df[df.iloc[:, 0] == '-50']
            value = df.iloc[:, 3].to_list()
            data[output_label + '-50'] = value
        else:
            assert False
            value = None

    data.to_csv(f'T={T}.csv', index=False)
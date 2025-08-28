import os
import pandas as pd

# Define the folder path containing the CSV files
folder_path = r'C:\Users\yw562\OneDrive - University of Cambridge\Data\lowt\20250207 1-2 pos\Saturated Properties'

# Initialize an empty DataFrame to store the extracted data
data = pd.DataFrame()

# Iterate over the range of T values (200, 220, ..., 320)
for T in range(200, 321, 20):
    # Initialize a list to store the FET values for the current T
    fet_values = []
    
    # Iterate over the range of FET values (FET, FET1, ..., FET7)
    for i in range(8):
        # Construct the FET label
        fet_label = f'FET{i}' if i > 0 else 'FET'
        
        # Construct the filename based on T and FET
        filename = f'Saturated_properties_forward_1-T={T}.0 K-{fet_label}.csv.txt'
        file_path = os.path.join(folder_path, filename)
        
        # Check if the file exists
        if os.path.exists(file_path):
            # Read the CSV file
            df = pd.read_csv(file_path, header=None)
            
            # Extract the value from the first row and second column
            value = df.iloc[0, 0] if not df.empty else None
        else:
            assert False
            value = None
        
        # Append the value to the list
        fet_values.append(value)
    
    # Add the FET values as a new row in the DataFrame
    data[f'T={T}'] = fet_values

# Set the index of the DataFrame to the FET labels
data.index = ['FET', 'FET1', 'FET2', 'FET3', 'FET4', 'FET5', 'FET6', 'FET7']

# Save the DataFrame to a CSV file
output_path = os.path.join(folder_path, '1-2 pos moblity extracted_data.csv')
data.to_csv(output_path)

print(f'Data has been successfully saved to {output_path}')

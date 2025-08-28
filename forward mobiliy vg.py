import os
import pandas as pd

# Define the folder path containing the CSV files
folder_path = r'C:\Users\yw562\OneDrive - University of Cambridge\Data\lowt\20250204 lowt\20250204 2-16 pos\2\Saturated Properties'

# Initialize an empty dictionary to store data
extracted_data = {}

all_files = []
# Iterate over all files in the folder
for filename in os.listdir(folder_path):
    if 'forward' in filename.lower() and (filename.endswith('.csv') or filename.endswith('.txt')):
        file_path = os.path.join(folder_path, filename)
        all_files.append(file_path)

# Sort files by modification time
all_files.sort(key=lambda x: os.path.getmtime(x))
for file_path in all_files:
        # Read the CSV file (ensure it's correctly parsed as CSV with commas)
        df = pd.read_csv(file_path, header=None)
        
        # Check if the file has at least two rows and three columns (to ensure there is a second column)
        if df.shape[0] > 1 and df.shape[1] >= 2:
            # Extract the second column (index 1) from the second row to the last row
            second_column_values = df.iloc[1:, 1].values  # 1 refers to the second column (indexing starts from 0)
            
            # Store the values in the dictionary with filename as the key
            extracted_data[file_path] = second_column_values

# Convert dictionary to DataFrame
result_df = pd.DataFrame(list(extracted_data.items()), columns=["Filename", "Value"])

# Save the DataFrame to a CSV file
output_path = os.path.join(folder_path, '2-16 pos mobility vg extracted_data.csv')
result_df.to_csv(output_path, index=False)

print(f'Data has been successfully saved to {output_path}')


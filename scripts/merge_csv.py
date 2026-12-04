import pandas as pd
from tkinter import Tk, filedialog

# Initialize Tkinter
root = Tk()
root.withdraw()  # Hide the root window

# Open file dialog to select multiple files
file_paths = filedialog.askopenfilenames(title="Select CSV files to merge", filetypes=[("CSV Files", "*.csv")])

# Check if any files were selected
if not file_paths:
    print("No files selected.")
else:
    # Read and concatenate all selected CSV files
    combined_df = pd.concat([pd.read_csv(file) for file in file_paths])

    # Ask for output file path
    output_path = filedialog.asksaveasfilename(defaultextension=".csv", filetypes=[("CSV Files", "*.csv")], title="Save combined CSV as")

    # Save the combined DataFrame as a new CSV file
    if output_path:
        combined_df.to_csv(output_path, index=False)
        print(f"Combined CSV saved as: {output_path}")
    else:
        print("No output file path selected.")

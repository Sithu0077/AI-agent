import pandas as pd
from analyzer import perform_analysis

# --- Configuration (Updated) ---
INPUT_DATA_PATH = 'data/sales_data.csv'  # Changed to .csv
OUTPUT_REPORT_PATH = 'output'

def main():
    """
    Main function to run the AI analysis agent.
    """
    print("--- 🚀 Starting AI CSV Analysis Agent ---")
    
    # Load the data from the CSV file
    try:
        # Switched from read_excel to read_csv
        dataframe = pd.read_csv(INPUT_DATA_PATH)
        print(f"✅ Successfully loaded data from '{INPUT_DATA_PATH}'")
    except FileNotFoundError:
        print(f"❌ ERROR: File not found at '{INPUT_DATA_PATH}'. Please check the path.")
        return
    except Exception as e:
        print(f"❌ An error occurred while reading the file: {e}")
        return

    # Run the analysis and generate the report
    perform_analysis(dataframe, OUTPUT_REPORT_PATH)

# --- Run the agent ---
if __name__ == "__main__":
    main()
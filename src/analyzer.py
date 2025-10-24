import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def perform_analysis(df, output_path):
    """
    Main function to perform a full analysis and generate visualizations.
    """
    print("--- 🧠 Starting Analysis ---")

    # Ensure the output directory exists
    os.makedirs(output_path, exist_ok=True)

    # 1. Generate and save summary statistics
    summary = df.describe(include='all').transpose()
    summary.to_csv(os.path.join(output_path, 'summary_statistics.csv'))
    print("✅ Summary statistics saved to summary_statistics.csv")

    # 2. Analyze and visualize correlations
    numeric_df = df.select_dtypes(include=['number'])
    if not numeric_df.empty:
        correlation_matrix = numeric_df.corr()
        plt.figure(figsize=(10, 8))
        sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm', fmt=".2f")
        plt.title('Correlation Heatmap of Numerical Columns')
        plt.savefig(os.path.join(output_path, 'correlation_heatmap.png'))
        plt.close()
        print("✅ Correlation heatmap saved.")

    # 3. Generate and save visualizations for each column
    for column in df.columns:
        plt.figure(figsize=(10, 6))
        
        # Plot histograms for numerical columns
        if pd.api.types.is_numeric_dtype(df[column]):
            sns.histplot(df[column], kde=True)
            plt.title(f'Distribution of {column}')
            plt.savefig(os.path.join(output_path, f'{column}_histogram.png'))

        # Plot bar charts for categorical columns
        elif pd.api.types.is_object_dtype(df[column]):
            sns.countplot(y=df[column], order=df[column].value_counts().index)
            plt.title(f'Count of {column}')
            plt.tight_layout() # Adjust layout to prevent labels from being cut off
            plt.savefig(os.path.join(output_path, f'{column}_barchart.png'))
            
        plt.close()

    print(f"✅ Visualizations for all columns saved to the '{output_path}' directory.")
    print("--- ✨ Analysis Complete ---")
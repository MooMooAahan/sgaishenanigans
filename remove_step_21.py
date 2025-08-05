import pandas as pd

def remove_step_21():
    """
    Remove all data lines that have a step value equal to 21 from RL_Compiled_Results.csv
    """
    
    # Path to the compiled results file
    input_file = "RL-Data/RL_Compiled_Results.csv"
    
    try:
        # Read the CSV file
        print(f"Reading {input_file}...")
        df = pd.read_csv(input_file)
        
        # Get initial count
        initial_count = len(df)
        print(f"Initial row count: {initial_count}")
        
        # Count rows with step = 21
        step_21_count = len(df[df['Step'] == 21])
        print(f"Rows with Step = 21: {step_21_count}")
        
        # Remove rows where Step = 21
        df_filtered = df[df['Step'] != 21]
        
        # Get final count
        final_count = len(df_filtered)
        print(f"Final row count: {final_count}")
        print(f"Rows removed: {initial_count - final_count}")
        
        # Save the filtered data back to the same file
        df_filtered.to_csv(input_file, index=False)
        
        print(f"\n✓ Successfully removed {step_21_count} rows with Step = 21")
        print(f"✓ Updated file: {input_file}")
        
        # Show summary of remaining step values
        print(f"\nRemaining Step values distribution:")
        step_counts = df_filtered['Step'].value_counts().sort_index()
        for step, count in step_counts.items():
            print(f"  Step {step}: {count} rows")
        
    except FileNotFoundError:
        print(f"✗ Error: File {input_file} not found")
    except Exception as e:
        print(f"✗ Error processing file: {e}")

if __name__ == "__main__":
    remove_step_21() 
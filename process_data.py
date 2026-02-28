import pandas as pd
import os

def process_data():
    data_dir = "data"
    output_file = "formatted_data.csv"
    
    # List of input files
    input_files = [
        os.path.join(data_dir, "daily_sales_data_0.csv"),
        os.path.join(data_dir, "daily_sales_data_1.csv"),
        os.path.join(data_dir, "daily_sales_data_2.csv")
    ]
    
    all_dfs = []
    
    for file in input_files:
        if not os.path.exists(file):
            print(f"File not found: {file}")
            continue
            
        df = pd.read_csv(file)
        
        # Filter for Pink Morsels only
        # The product name is "pink morsel" in the CSV
        df = df[df['product'] == 'pink morsel']
        
        # Process price: remove '$' and convert to float
        df['price'] = df['price'].str.replace('$', '', regex=False).astype(float)
        
        # Calculate sales: price * quantity
        df['sales'] = df['price'] * df['quantity']
        
        # Select and rename fields: Sales, Date, Region
        df = df[['sales', 'date', 'region']]
        df.columns = ['Sales', 'Date', 'Region']
        
        all_dfs.append(df)
    
    # Combine all dataframes
    if all_dfs:
        final_df = pd.concat(all_dfs, ignore_index=True)
        # Save to output file
        final_df.to_csv(output_file, index=False)
        print(f"Data processed successfully. Output saved to {output_file}")
    else:
        print("No data processed.")

if __name__ == "__main__":
    process_data()

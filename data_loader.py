import gdown
import os

# Google Drive file IDs
fear_greed_id = "1PgQC0tO8XN-wqkNyghWc_-mnrYv_nhSf"
hyperliquid_id = "1IAfLZwu6rJzyWKgBToqwSmmVYU6VbjVs"

def download_file(file_id, output_name):
    # Output file
    if not os.path.exists(output_name):
        print(f"Downloading {output_name}...")
        url = f'https://drive.google.com/uc?id={file_id}'
        gdown.download(url, output_name, quiet=False)
    else:
        print(f"{output_name} already exists.")

if __name__ == "__main__":
    download_file(fear_greed_id, "fear_greed.csv")
    download_file(hyperliquid_id, "hyperliquid.csv")
    
    import pandas as pd
    fg_df = pd.read_csv("fear_greed.csv")
    hl_df = pd.read_csv("hyperliquid.csv")
    
    print("\n--- Fear/Greed Dataset ---")
    print(f"Shape: {fg_df.shape}")
    print(f"Missing Values:\n{fg_df.isnull().sum()}")
    print(f"Duplicates: {fg_df.duplicated().sum()}")
    print("Columns:", fg_df.columns.tolist())
    print(fg_df.head())
    
    print("\n--- Hyperliquid Dataset ---")
    print(f"Shape: {hl_df.shape}")
    print(f"Missing Values:\n{hl_df.isnull().sum()}")
    print(f"Duplicates: {hl_df.duplicated().sum()}")
    print("Columns:", hl_df.columns.tolist())
    print(hl_df.head(2))

import pandas as pd

fg_df = pd.read_csv("fear_greed.csv")
hl_df = pd.read_csv("hyperliquid.csv")

with open("eda_info.txt", "w") as f:
    f.write("--- Fear/Greed Dataset ---\n")
    f.write(f"Shape: {fg_df.shape}\n")
    f.write("Columns: " + ", ".join(fg_df.columns) + "\n")
    f.write("Missing values:\n" + str(fg_df.isnull().sum()) + "\n")
    f.write("Sample:\n" + str(fg_df.head(2)) + "\n\n")

    f.write("--- Hyperliquid Dataset ---\n")
    f.write(f"Shape: {hl_df.shape}\n")
    f.write("Columns: " + ", ".join(hl_df.columns) + "\n")
    f.write("Missing values:\n" + str(hl_df.isnull().sum()) + "\n")
    f.write("Sample:\n" + str(hl_df.head(2)) + "\n")

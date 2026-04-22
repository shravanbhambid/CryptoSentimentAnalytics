import pandas as pd
hl_df = pd.read_csv("hyperliquid.csv")
with open("hl_sample.txt", "w") as f:
    f.write(hl_df.head(5).to_string() + "\n")

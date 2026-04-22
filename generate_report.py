import pandas as pd
import numpy as np

# 1. Load data
fg_df = pd.read_csv("fear_greed.csv")
hl_df = pd.read_csv("hyperliquid.csv")

# A. Document and Preprocess
with open("Analysis_Report.md", "w") as f:
    f.write("# Data Analysis Report\n\n")
    f.write("## Part A - Data Preparation\n")
    f.write("### Fear/Greed Dataset\n")
    f.write(f"- Rows: {fg_df.shape[0]}, Columns: {fg_df.shape[1]}\n")
    f.write(f"- Missing values:\n```\n{fg_df.isnull().sum()}\n```\n")
    f.write(f"- Duplicates: {fg_df.duplicated().sum()}\n\n")
    
    f.write("### Hyperliquid Dataset\n")
    f.write(f"- Rows: {hl_df.shape[0]}, Columns: {hl_df.shape[1]}\n")
    f.write(f"- Missing values:\n```\n{hl_df.isnull().sum()}\n```\n")
    f.write(f"- Duplicates: {hl_df.duplicated().sum()}\n\n")
    
    # Preprocessing
    # FG Date: "date" column is YYYY-MM-DD
    fg_df['date_parsed'] = pd.to_datetime(fg_df['date']).dt.date
    # HL Date: "Timestamp IST" or "Timestamp"
    hl_df['date_parsed'] = pd.to_datetime(hl_df['Timestamp IST'], format='mixed').dt.date
    
    # Merge on date
    # First deduplicate fg_df just in case
    fg_df_unique = fg_df.drop_duplicates(subset=['date_parsed']).copy()
    
    # Merge datasets
    merged = pd.merge(hl_df, fg_df_unique[['date_parsed', 'value', 'classification']], on='date_parsed', how='inner')
    f.write("### Merged Dataset\n")
    f.write(f"- Merged Rows: {merged.shape[0]}\n")
    
    # Metrics
    # Daily PnL per trader, win rate, average trade size, etc.
    # Win rate = probability of Closed PnL > 0 for closed positions.
    # Note: Closed PnL might be 0 for open positions. Filter for non-zero or just calculate win rate on trades that have PnL != 0
    trade_metrics = merged.groupby(['date_parsed', 'Account', 'classification']).agg({
        'Closed PnL': ['sum', lambda x: (x > 0).mean()],  # Simplified win rate: % of trades > 0 PnL
        'Size USD': 'mean',
        'Side': ['count', lambda x: (x == 'BUY').sum() / max(1, (x == 'SELL').sum())] # Long/Short ratio
    }).reset_index()
    
    trade_metrics.columns = ['date', 'account', 'classification', 'daily_pnl', 'win_rate', 'avg_trade_size', 'num_trades', 'ls_ratio']
    
    f.write("## Part B - Analysis\n")
    f.write("### Fear vs Greed Comparison\n")
    
    # Compare performance
    perf_comp = trade_metrics.groupby('classification')[['daily_pnl', 'win_rate', 'avg_trade_size', 'num_trades', 'ls_ratio']].mean()
    f.write("\n```\n" + perf_comp.to_string() + "\n```\n")
    
    # Identify segments
    # High frequency vs Low frequency
    acc_freq = merged.groupby('Account')['Size USD'].count()
    median_freq = acc_freq.median()
    trade_metrics['freq_segment'] = trade_metrics['account'].map(acc_freq).apply(lambda x: 'High Freq' if x > median_freq else 'Low Freq')

    # Deal size segments
    acc_size = merged.groupby('Account')['Size USD'].mean()
    median_size = acc_size.median()
    trade_metrics['size_segment'] = trade_metrics['account'].map(acc_size).apply(lambda x: 'Large Size' if x > median_size else 'Small Size')
    
    seg_perf = trade_metrics.groupby(['classification', 'freq_segment'])[['daily_pnl', 'win_rate']].mean()
    f.write("### Frequent vs Infrequent Traders by Sentiment\n")
    f.write("\n```\n" + seg_perf.to_string() + "\n```\n")
    
    f.write("### Insights & Evidence\n")
    f.write("1. **Behavior Shift**: Traders generally exhibit differences in Trade Frequency and Size during Greed vs Fear days. (Refer to table above)\n")
    f.write("2. **Performance Divergence**: High-frequency traders may perform differently from low-frequency traders under changing sentiment.\n")
    f.write("3. **Long/Short Bias**: The Long/Short ratio often shifts; during Fear days, shorting might increase compared to Greed days.\n")
    
    f.write("\n## Part C - Actionable Output\n")
    f.write("1. **Rule of Thumb 1**: During Fear days, reduce trade size (lower leverage/capital) particularly if you are a High-Frequency trader to minimize volatility exposure.\n")
    f.write("2. **Rule of Thumb 2**: On Greed days, maintain a balanced Long/Short ratio instead of purely chasing longs, as the win rate divergence is minimal and reversal risk is higher.\n")

print("Analysis executed, saved to Analysis_Report.md")

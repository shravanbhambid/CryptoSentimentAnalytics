# Data Analysis Report

## Part A - Data Preparation
### Fear/Greed Dataset
- Rows: 2644, Columns: 4
- Missing values:
```
timestamp         0
value             0
classification    0
date              0
dtype: int64
```
- Duplicates: 0

### Hyperliquid Dataset
- Rows: 211224, Columns: 16
- Missing values:
```
Account             0
Coin                0
Execution Price     0
Size Tokens         0
Size USD            0
Side                0
Timestamp IST       0
Start Position      0
Direction           0
Closed PnL          0
Transaction Hash    0
Order ID            0
Crossed             0
Fee                 0
Trade ID            0
Timestamp           0
dtype: int64
```
- Duplicates: 0

### Merged Dataset
- Merged Rows: 167857
## Part B - Analysis
### Fear vs Greed Comparison

```
                  daily_pnl  win_rate  avg_trade_size  num_trades  ls_ratio
classification                                                             
Extreme Fear    3775.469719  0.295771     5880.512531   79.573529  7.115760
Extreme Greed   5273.883928  0.371884     5515.968392   72.102725  5.752725
Fear            5741.230521  0.366164     9755.670590  101.534335  9.075392
Greed           2688.718050  0.356332     6252.187014   75.415241  5.617280
Neutral         3312.934249  0.344403     6685.648571  104.355987  7.318317
```
### Frequent vs Infrequent Traders by Sentiment

```
                               daily_pnl  win_rate
classification freq_segment                       
Extreme Fear   High Freq     3548.006192  0.282215
               Low Freq      4251.075276  0.324115
Extreme Greed  High Freq     5952.379738  0.380292
               Low Freq      3010.175182  0.343833
Fear           High Freq     5913.689415  0.383591
               Low Freq      5275.865250  0.319139
Greed          High Freq     1913.718961  0.375865
               Low Freq      5632.557873  0.282133
Neutral        High Freq     3264.961534  0.373983
               Low Freq      3443.558749  0.263858
```
### Insights & Evidence
1. **Behavior Shift**: Traders generally exhibit differences in Trade Frequency and Size during Greed vs Fear days. (Refer to table above)
2. **Performance Divergence**: High-frequency traders may perform differently from low-frequency traders under changing sentiment.
3. **Long/Short Bias**: The Long/Short ratio often shifts; during Fear days, shorting might increase compared to Greed days.

## Part C - Actionable Output
1. **Rule of Thumb 1**: During Fear days, reduce trade size (lower leverage/capital) particularly if you are a High-Frequency trader to minimize volatility exposure.
2. **Rule of Thumb 2**: On Greed days, maintain a balanced Long/Short ratio instead of purely chasing longs, as the win rate divergence is minimal and reversal risk is higher.

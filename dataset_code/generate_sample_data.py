"""Generate a tiny sample dataset for smoke-testing the pipeline.
This creates a CSV with minimal columns referenced in the code.
Adjust columns or locations to match your environment or process_on_raw_data expectations.
"""
import os
import pandas as pd
import numpy as np

SAVE_DIR = os.path.join(os.getcwd(), 'sample_data')
os.makedirs(SAVE_DIR, exist_ok=True)

# create a small dataframe of 100 rows with the columns referenced in README and code
n = 100
rng = np.random.RandomState(42)

df = pd.DataFrame({
    'preClosePrice': rng.uniform(10, 100, n),
    'openPrice': rng.uniform(10, 100, n),
    'closePrice': rng.uniform(10, 100, n),
    'turnoverVol': rng.uniform(1000, 10000, n),
    'highestPrice': rng.uniform(10, 100, n),
    'lowestPrice': rng.uniform(10, 100, n),
})

csv_path = os.path.join(SAVE_DIR, 'sample_market_data.csv')
df.to_csv(csv_path, index=False)
print('Wrote sample data to', csv_path)

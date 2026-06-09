# scripts/vendor_analysis.py


import pandas as pd
import os
from pathlib import Path

# =====================================================
# CONFIGURATION
# =====================================================

INPUT_FILE = "/home/rajat/Documents/vendor-analysis/scripts/Copy of A - TEMPLATE - RWA - Vendor Spend Strategy Rajat Patyal - Vendor Analysis Assessment.csv"

OUTPUT_DIR = "/home/rajat/Documents/vendor-analysis/output"

BATCH_SIZE = 50

os.makedirs(OUTPUT_DIR, exist_ok=True)

# =====================================================
# LOAD DATA
# =====================================================

print("Loading vendor file...")

df = pd.read_csv(INPUT_FILE)

print(f"Loaded {len(df)} records")

print("\nColumns found:")
for c in df.columns:
    print("-", c)

# =====================================================
# IDENTIFY VENDOR COLUMN
# =====================================================

vendor_col = None

for c in df.columns:
    if "vendor" in c.lower():
        vendor_col = c
        break

if vendor_col is None:
    vendor_col = df.columns[0]

print(f"\nVendor column selected: {vendor_col}")

# =====================================================
# CREATE WORKING DATASET
# =====================================================

working_df = df.copy()

working_df["Department"] = ""
working_df["Vendor Description"] = ""
working_df["Strategic Recommendation"] = ""
working_df["Reason"] = ""

# =====================================================
# SAVE TEMPLATE
# =====================================================

template_file = os.path.join(
    OUTPUT_DIR,
    "vendor_analysis_template.xlsx"
)

working_df.to_excel(
    template_file,
    index=False
)

print(f"\nTemplate created:")
print(template_file)

# =====================================================
# CREATE BATCHES FOR CLAUDE
# =====================================================

num_batches = (
    len(working_df) + BATCH_SIZE - 1
) // BATCH_SIZE

for i in range(num_batches):

    start = i * BATCH_SIZE
    end = min(
        start + BATCH_SIZE,
        len(working_df)
    )

    batch = working_df.iloc[start:end]

    batch_file = os.path.join(
        OUTPUT_DIR,
        f"batch_{i+1}.csv"
    )

    batch.to_csv(
        batch_file,
        index=False
    )

    print(
        f"Created {batch_file}"
    )

print("\nDone.")


import os
import pandas as pd

def run_load(df, output_path="results/final.parquet"):
    """
    Saves the transformed DataFrame to the final destination.
    """
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    df.to_parquet(output_path, index=False)
    print(f"Data successfully loaded to {output_path}")

if __name__ == "__main__":
    # For testing purposes only
    pass
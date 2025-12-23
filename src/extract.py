import pandas as pd
from src.logger import get_logger

logger = get_logger("extract")

def extract(path="data/raw/sales.csv"):
    logger.info(f"Reading data from {path}")
    df = pd.read_csv(path)
    logger.info(f"Extracted {len(df)} rows")
    return df

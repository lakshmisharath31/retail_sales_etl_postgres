import os
from src.logger import get_logger

logger = get_logger("transform")

def transform(df):
    logger.info("Starting transformation")

    # 1️ Apply transformation FIRST
    df["total_amount"] = df["price"] * df["quantity"]

    # 2️ Ensure staging directory exists
    os.makedirs("data/staging", exist_ok=True)

    # 3️ Write transformed data to staging
    df.to_csv("data/staging/sales_stage.csv", index=False)

    logger.info("Transformation complete")
    return df

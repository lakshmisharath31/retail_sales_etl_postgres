import os
from sqlalchemy import create_engine
from src.logger import get_logger

logger = get_logger("load")

def load(df, table_name="sales"):
    user = os.getenv("POSTGRES_USER")
    password = os.getenv("POSTGRES_PASSWORD")
    db = os.getenv("POSTGRES_DB")
    host = os.getenv("POSTGRES_HOST", "postgres")
    port = os.getenv("POSTGRES_PORT", "5432")

    logger.info("Connecting to Postgres")
    engine = create_engine(
        f"postgresql://{user}:{password}@{host}:{port}/{db}"
    )

    logger.info(f"Loading data into table: {table_name}")
    df.to_csv("data/processed/sales_loaded.csv", index=False)

    df.to_sql(table_name, engine, if_exists="replace", index=False)
    logger.info("Load completed")

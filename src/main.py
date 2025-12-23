from src.logger import get_logger
from src.extract import extract
from src.transform import transform
from src.load import load



logger = get_logger("main")

def run():
    try:
        logger.info("ETL pipeline started")
        df = extract()
        df = transform(df)
        load(df)
        logger.info("ETL pipeline completed successfully")
    except Exception as e:
        logger.exception(f"ETL pipeline failed: {e}")
        raise

if __name__ == "__main__":
    run()

import logging

from ingestion.extract import extract_csv
from ingestion.validate import validate_customer_data
from ingestion.quarantine import save_quarantine_data
from ingestion.quality_report import generate_quality_report


# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler("pipeline.log"),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)


def main():

    logger.info("Starting customer ingestion pipeline")

    try:

        # Step 1: Extract
        logger.info("Starting data extraction")

        customers = extract_csv(
            "data/raw/customers.csv"
        )

        # Step 2: Validate
        logger.info("Starting data validation")

        valid_data, invalid_data = validate_customer_data(
            customers
        )

        # Step 3: Quarantine invalid records
        logger.info("Starting data quarantine")

        save_quarantine_data(
            invalid_data,
            "data/quarantine/invalid_customers.csv"
        )

        # Step 4: Generate data quality report
        logger.info("Generating data quality report")

        generate_quality_report(
            total_records=len(customers),
            valid_data=valid_data,
            invalid_data=invalid_data,
            output_path="data/reports/data_quality_report.csv"
        )

        logger.info(
            "Customer ingestion pipeline completed successfully"
        )

    except Exception:

        logger.exception("Customer ingestion pipeline failed")
        raise


if __name__ == "__main__":
    main()
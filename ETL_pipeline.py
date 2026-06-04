import sqlite3
import pandas as pd
import datetime
import time
import logging
import random

# Configure logging
logging.basicConfig(
    filename="etl_pipeline.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# Database Configuration
DB_NAME = "weather_data.db"
TABLE_NAME = "weather"

# Sample Cities
CITIES = ["New York", "London", "Mumbai", "Bangalore", "Tokyo"]

# Weather Conditions
WEATHER_CONDITIONS = [
    "Clear", "Cloudy", "Rainy",
    "Stormy", "Snowy", "Foggy", "Windy"
]


def extract_weather_data():
    """Generate synthetic weather data."""
    
    city = random.choice(CITIES)

    data = {
        "city": city,
        "temperature": round(random.uniform(-10, 40), 2),
        "humidity": random.randint(20, 100),
        "pressure": random.randint(980, 1050),
        "weather": random.choice(WEATHER_CONDITIONS),
        "wind_speed": round(random.uniform(0, 20), 2),
        "date_time": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    logging.info(f"Generated synthetic weather data for {city}")
    return data


def transform_weather_data(data):
    """Transform data into DataFrame."""

    try:
        df = pd.DataFrame([data])

        # Example transformation
        df["temperature_f"] = round(
            (df["temperature"] * 9/5) + 32,
            2
        )

        logging.info("Data transformed successfully")
        return df

    except Exception as e:
        logging.error(f"Transformation failed: {e}")
        return None


def load_data_to_db(df):
    """Load data into SQLite database."""

    try:
        conn = sqlite3.connect(DB_NAME)

        df.to_sql(
            TABLE_NAME,
            conn,
            if_exists="append",
            index=False
        )

        conn.close()

        logging.info("Data loaded into database successfully")

    except Exception as e:
        logging.error(f"Database load failed: {e}")


def run_etl():
    """Run ETL process."""

    logging.info("ETL Process Started")

    data = extract_weather_data()

    df = transform_weather_data(data)

    if df is not None:
        load_data_to_db(df)

    logging.info("ETL Process Completed")


if __name__ == "__main__":

    # Run once for testing
    run_etl()

    print("ETL pipeline executed successfully!")
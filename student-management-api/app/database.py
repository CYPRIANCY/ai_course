
import os

import psycopg
from psycopg.rows import dict_row
from dotenv import load_dotenv

# Load environment variables from the .env file
load_dotenv()


def get_connection():
    """
    Create and return a connection to the PostgreSQL database.
    """

    return psycopg.connect(
        host=os.getenv("DB_HOST"),
        port=int(os.getenv("DB_PORT", "5432")),
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        row_factory=dict_row
    )

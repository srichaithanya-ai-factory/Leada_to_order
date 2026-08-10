import os
import psycopg2

from dotenv import load_dotenv

load_dotenv()


def get_connection():

    return psycopg2.connect(

        host=os.getenv(
            "SALES_DB_HOST"
        ),

        port=os.getenv(
            "SALES_DB_PORT"
        ),

        database=os.getenv(
            "SALES_DB_NAME"
        ),

        user=os.getenv(
            "SALES_DB_USER"
        ),

        password=os.getenv(
            "SALES_DB_PASSWORD"
        )
    )


def save_lead(lead):

    connection = get_connection()

    cursor = connection.cursor()

    query = """
        INSERT INTO leads
        (
            customer_name,
            phone,
            email,
            company,
            product_interest,
            requirement,
            location,
            status,
            synced_to_order
        )
        VALUES
        (
            %s,
            %s,
            %s,
            %s,
            %s,
            %s,
            %s,
            %s,
            FALSE
        )
    """

    cursor.execute(
        query,
        (
            lead.get("customer_name"),
            lead.get("phone"),
            lead.get("email"),
            lead.get("company"),
            lead.get("product_interest"),
            lead.get("requirement"),
            lead.get("location"),
            lead.get("lead_status")
        )
    )

    connection.commit()

    cursor.close()
    connection.close()
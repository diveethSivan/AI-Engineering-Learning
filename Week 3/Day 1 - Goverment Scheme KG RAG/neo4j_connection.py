import os
import certifi

from pathlib import Path
from dotenv import load_dotenv
from neo4j import GraphDatabase


PROJECT_ROOT = Path(__file__).resolve().parents[2]
ENV_FILE = PROJECT_ROOT / ".env"

load_dotenv(
    ENV_FILE,
    override=True,
    interpolate=False
)

# Configure trusted SSL certificates
os.environ.setdefault("SSL_CERT_FILE", certifi.where())


class Neo4jConnection:

    def __init__(self):

        self.uri = os.getenv("NEO4J_URI")
        self.username = os.getenv("NEO4J_USERNAME")
        self.password = os.getenv("NEO4J_PASSWORD")
        self.database = os.getenv("NEO4J_DATABASE")

        if not all([
            self.uri,
            self.username,
            self.password,
            self.database
        ]):
            raise ValueError(
                "Neo4j connection configuration is missing."
            )

        self.driver = GraphDatabase.driver(
            self.uri,
            auth=(self.username, self.password)
        )

    def verify_connection(self):

        self.driver.verify_connectivity()

        print("Neo4j connection established successfully.")

    def execute_query(self, query, parameters=None):

        records, summary, keys = self.driver.execute_query(
            query,
            parameters_=parameters or {},
            database_=self.database
        )

        return [record.data() for record in records]

    def close(self):

        self.driver.close()

        print("Neo4j connection closed.")


def main():

    connection = None

    try:

        connection = Neo4jConnection()

        connection.verify_connection()

        result = connection.execute_query(
            "RETURN 'Hello from Python' AS message"
        )

        print("Query Result:", result)

    except Exception as error:

        print("Neo4j Error:", error)
        raise

    finally:

        if connection is not None:
            connection.close()


if __name__ == "__main__":
    main()
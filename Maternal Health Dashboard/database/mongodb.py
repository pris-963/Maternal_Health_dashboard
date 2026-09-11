
import os

from pymongo import MongoClient
from pymongo.errors import ConnectionFailure, ConfigurationError
from dotenv import load_dotenv

load_dotenv()

MONGO_URI = os.getenv(
    "MONGO_URI",
    "mongodb://localhost:27017"
)

MONGO_DATABASE = os.getenv(
    "MONGO_DATABASE",
    "maternal_health"
)

_client = None
_database = None


def connect_db():
    """
    Connect to MongoDB and return the database.
    """

    global _client
    global _database

    if _database is not None:
        return _database

    try:
        _client = MongoClient(
            MONGO_URI,
            serverSelectionTimeoutMS=5000
        )

        # Test the connection
        _client.admin.command("ping")

        _database = _client[MONGO_DATABASE]

        print("MongoDB connected successfully.")
        print(f"Database: {MONGO_DATABASE}")

        return _database

    except (ConnectionFailure, ConfigurationError) as error:
        print("MongoDB connection failed.")
        print(f"Error: {error}")

        _client = None
        _database = None

        return None

    except Exception as error:
        print("MongoDB connection error.")
        print(f"Error: {error}")

        _client = None
        _database = None

        return None


def get_database():
    """
    Return the MongoDB database.

    This function is used by services and routes.
    """

    global _database

    if _database is None:
        return connect_db()

    return _database


def get_db():
    """
    Alias for get_database().
    """

    return get_database()


def get_collection(collection_name):
    """
    Return a MongoDB collection.
    """

    database = get_database()

    if database is None:
        return None

    return database[collection_name]


def close_db():
    """
    Close the MongoDB connection.
    """

    global _client
    global _database

    if _client is not None:
        _client.close()

    _client = None
    _database = None

    print("MongoDB connection closed.")


def database_health():
    """
    Check MongoDB connection status.
    """

    database = get_database()

    if database is None:
        return {
            "status": "disconnected",
            "database": MONGO_DATABASE
        }

    try:
        database.command("ping")

        return {
            "status": "connected",
            "database": MONGO_DATABASE
        }

    except Exception as error:
        return {
            "status": "error",
            "database": MONGO_DATABASE,
            "message": str(error)
        }


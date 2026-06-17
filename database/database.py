# Import create_engine to connect Python with the database
from sqlalchemy import create_engine

# Import declarative_base to create ORM models (tables)
from sqlalchemy.orm import declarative_base

# Import sessionmaker to create database sessions
from sqlalchemy.orm import sessionmaker


# Database URL
# sqlite:/// means create a SQLite database in the current project folder
DATABASE_URL = "sqlite:///suraksha.db"


# Create a database engine
# Engine acts as the communication bridge between Python and SQLite
engine = create_engine(

    # Database location
    DATABASE_URL,

    # SQLite-specific setting
    # Allows multiple threads to access the database
    connect_args={"check_same_thread": False}
)


# Create a session factory
# Sessions are used to perform database operations
SessionLocal = sessionmaker(

    # Changes are not committed automatically
    autocommit=False,

    # Changes are not flushed automatically
    autoflush=False,

    # Connect this session to our engine
    bind=engine
)


# Create a base class
# Every database model will inherit from this Base class
Base = declarative_base()
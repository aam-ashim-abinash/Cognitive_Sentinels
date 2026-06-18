# Import database engine
from database.database import engine

# Import Base class
from database.models import Base


# Create all tables defined in models.py
Base.metadata.create_all(

    # Use our database connection
    bind=engine
)


# Print success message
print(
    "Database created successfully!"
)

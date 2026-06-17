# Import different SQL column types
from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import Float
from sqlalchemy import DateTime
from sqlalchemy import ForeignKey

# Import relationship for table relationships
from sqlalchemy.orm import relationship

# Import Base from database.py
from database.database import Base

# Import datetime for upload timestamps
from datetime import datetime


# ---------------- DOCUMENT TABLE ----------------

# Create Document table
class Document(Base):

    # Database table name
    __tablename__ = "documents"

    # Primary key
    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    # Uploaded file name
    filename = Column(
        String,
        nullable=False
    )

    # Salary Slip / Bank Statement etc.
    document_type = Column(
        String
    )

    # Upload timestamp
    upload_time = Column(

        DateTime,

        # Automatically set current time
        default=datetime.utcnow
    )

    # Fraud risk score
    risk_score = Column(

        Float,

        # Initial value
        default=0
    )

    # Current status
    status = Column(

        String,

        # Initial status
        default="Pending"
    )

    # Relationship with findings table
    findings = relationship(

        "Finding",

        # Two-way relationship
        back_populates="document"
    )

    # Relationship with extracted data table
    extracted_data = relationship(

        "ExtractedData",

        # Two-way relationship
        back_populates="document",

        # One document has one extracted record
        uselist=False
    )


# ---------------- FINDINGS TABLE ----------------

class Finding(Base):

    # Table name
    __tablename__ = "findings"

    # Primary key
    id = Column(
        Integer,
        primary_key=True
    )

    # Foreign key
    # Links finding to document
    document_id = Column(

        Integer,

        ForeignKey("documents.id")
    )

    # Fraud finding description
    finding = Column(
        String
    )

    # Confidence score
    confidence = Column(
        Float
    )

    # Relationship back to document
    document = relationship(

        "Document",

        back_populates="findings"
    )


# ---------------- OCR DATA TABLE ----------------

class ExtractedData(Base):

    # Table name
    __tablename__ = "extracted_data"

    # Primary key
    id = Column(
        Integer,
        primary_key=True
    )

    # Foreign key
    document_id = Column(

        Integer,

        ForeignKey("documents.id")
    )

    # Employee name
    employee_name = Column(
        String
    )

    # Salary amount
    salary = Column(
        String
    )

    # Account number
    account_number = Column(
        String
    )

    # Date found in document
    date = Column(
        String
    )

    # Relationship back to document
    document = relationship(

        "Document",

        back_populates="extracted_data"
    )
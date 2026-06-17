# Import Document model
from database.models import Document


# Create a new document record
def create_document(

    db,

    filename,

    document_type
):

    # Create document object
    document = Document(

        filename=filename,

        document_type=document_type
    )

    # Add object to session
    db.add(document)

    # Save changes in database
    db.commit()

    # Refresh object
    # Fetch latest values from database
    db.refresh(document)

    # Return created document
    return document


# Get all documents
def get_all_documents(db):

    # Return all rows
    return db.query(Document).all()


# Get document using ID
def get_document_by_id(

    db,

    document_id
):

    # Search document table
    return (

        db.query(Document)

        .filter(
            Document.id == document_id
        )

        .first()
    )
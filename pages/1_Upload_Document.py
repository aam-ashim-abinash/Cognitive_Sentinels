# Import streamlit
import streamlit as st

# Import os for file handling
import os

# Import SessionLocal to connect to database
from database.database import SessionLocal

# Import create_document function
from database.crud import create_document


# Page title
st.title("📄 SuRaksha AI - Document Upload")


# Create database session
db = SessionLocal()


# Create upload widget
uploaded_file = st.file_uploader(

    # Label shown to user
    "Upload Salary Slip",

    # Allowed file types
    type=["png", "jpg", "jpeg", "pdf"]
)


# If user uploads a file
if uploaded_file:

    # Folder path
    upload_folder = "uploads/originals"

    # Create folder if not present
    os.makedirs(
        upload_folder,
        exist_ok=True
    )

    # Full file path
    file_path = os.path.join(
        upload_folder,
        uploaded_file.name
    )

    # Save uploaded file
    with open(
        file_path,
        "wb"
    ) as f:

        # Write file bytes
        f.write(
            uploaded_file.getbuffer()
        )

    # Save record in database
    document = create_document(

        db=db,

        filename=uploaded_file.name,

        document_type="Salary Slip"
    )

    # Success message
    st.success(
        "Document uploaded successfully!"
    )

    # Display information
    st.write("Document ID:", document.id)

    st.write("Filename:", document.filename)

    st.write("Status:", document.status)
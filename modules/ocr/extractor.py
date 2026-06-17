# Import EasyOCR
import easyocr


# Create OCR reader
# English language only for now
reader = easyocr.Reader(
    ['en']
)


# Function to extract text
def extract_text(image_path):

    # Read text from image
    result = reader.readtext(
        image_path
    )

    # Store extracted text
    text = ""

    # Loop through all detected text
    for item in result:

        # item[1] contains actual text
        text += item[1] + "\n"

    # Return final text
    return text
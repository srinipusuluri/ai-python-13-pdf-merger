#!pip install pypdf  # remove comment to install in case you get an error
from google.colab import files  # Colab file upload/download tools
from pypdf import PdfWriter  # External library class for writing PDFs
uploaded = files.upload()  # Select multiple PDF files
writer = PdfWriter()  # Create a new PDF writer
for filename in uploaded:  # Loop through uploaded filenames
    if filename.lower().endswith(".pdf"):  # Keep PDF files only
        writer.append(filename)  # Add pages from this PDF
with open("merged.pdf", "wb") as output_file:  # Open output in binary write mode
    writer.write(output_file)  # Write combined PDF
files.download("merged.pdf")  # Download result

"""
Resume Parser — extracts text from PDF and DOCX files.
"""

import io
from PyPDF2 import PdfReader


class ResumeParser:
    """Extracts raw text from uploaded resume files."""

    def parse(self, uploaded_file) -> str:
        """
        Parse an uploaded file and return extracted text.
        Supports PDF and DOCX formats.
        """
        filename = uploaded_file.name.lower()

        if filename.endswith(".pdf"):
            return self._parse_pdf(uploaded_file)
        elif filename.endswith(".docx"):
            return self._parse_docx(uploaded_file)
        else:
            raise ValueError(f"Unsupported file format: {filename}")

    def _parse_pdf(self, uploaded_file) -> str:
        """Extract text from a PDF file."""
        reader = PdfReader(io.BytesIO(uploaded_file.read()))
        pages = []
        for page in reader.pages:
            text = page.extract_text()
            if text and text.strip():
                pages.append(text.strip())
        return "\n\n".join(pages)

    def _parse_docx(self, uploaded_file) -> str:
        """Extract text from a DOCX file."""
        try:
            from docx import Document
        except ImportError:
            raise ImportError(
                "python-docx is required for DOCX support. "
                "Install it with: pip install python-docx"
            )

        doc = Document(io.BytesIO(uploaded_file.read()))
        paragraphs = []
        for para in doc.paragraphs:
            if para.text.strip():
                paragraphs.append(para.text.strip())
        return "\n\n".join(paragraphs)

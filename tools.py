# tools.py

import os
from dotenv import load_dotenv
load_dotenv()

from crewai.tools import tool
from crewai_tools import PDFSearchTool

# =========================
# Financial Document Reader Tool
# =========================
pdf_tool = PDFSearchTool()

class FinancialDocumentTool:

    @tool("Read financial document")
    def read_data_tool(path: str) -> str:
        """
        Reads and extracts text from a financial PDF document.

        Args:
            path (str): Path to the financial PDF file

        Returns:
            str: Extracted financial document text
        """
        try:
            result = pdf_tool.run(path)
            return result
        except Exception as e:
            return f"Error reading financial document: {str(e)}"
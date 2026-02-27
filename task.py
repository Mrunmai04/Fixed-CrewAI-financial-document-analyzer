# tasks.py

from crewai import Task
from agents import financial_analyst
from tools import FinancialDocumentTool

# =========================
# Financial Document Analysis Task
# =========================
analyze_financial_document = Task(
    description=(
        "Analyze the provided financial document and answer the user query: {query}\n\n"
        "Steps:\n"
        "1. Read the uploaded financial document using the tool\n"
        "2. Extract key financial metrics (revenue, profit, debt, growth, etc.)\n"
        "3. Identify company performance trends\n"
        "4. Assess financial risks\n"
        "5. Provide evidence-based financial insights\n"
    ),
    expected_output=(
        "Structured financial analysis containing:\n"
        "- Summary of company financial health\n"
        "- Key financial metrics\n"
        "- Performance trends\n"
        "- Risk assessment\n"
        "- Investment outlook"
    ),
    agent=financial_analyst,
    tools=[FinancialDocumentTool.read_data_tool],
    async_execution=False,
)
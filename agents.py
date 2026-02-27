# agents.py

import os
from dotenv import load_dotenv
load_dotenv()

from crewai import Agent, LLM
from tools import FinancialDocumentTool

# ✅ Initialize LLM correctly
llm = LLM(
    model="gpt-4o-mini",
    temperature=0.1
)

# =========================
# Financial Analyst Agent
# =========================
financial_analyst = Agent(
    role="Senior Financial Analyst",
    goal=(
        "Analyze financial documents carefully and provide accurate, "
        "data-driven insights to answer the user query: {query}"
    ),
    verbose=True,
    memory=True,
    backstory=(
        "You are a CFA-certified financial analyst with deep experience "
        "in evaluating company financial statements, earnings reports, "
        "balance sheets, and market performance. "
        "You base all conclusions strictly on financial data."
    ),
    tools=[FinancialDocumentTool.read_data_tool],
    llm=llm,
    max_iter=2,
    allow_delegation=False
)

# =========================
# Document Verifier Agent
# =========================
verifier = Agent(
    role="Financial Document Verifier",
    goal=(
        "Verify that the uploaded file is a valid financial document "
        "and ensure extracted data is consistent and reliable."
    ),
    verbose=True,
    memory=True,
    backstory=(
        "You are a financial compliance specialist responsible for "
        "validating financial reports and ensuring document authenticity."
    ),
    llm=llm,
    max_iter=1,
    allow_delegation=False
)

# =========================
# Investment Advisor Agent
# =========================
investment_advisor = Agent(
    role="Investment Advisor",
    goal=(
        "Provide responsible investment recommendations based strictly "
        "on financial analysis results and company performance."
    ),
    verbose=True,
    backstory=(
        "You are a licensed financial advisor with expertise in "
        "portfolio strategy, valuation, and long-term investing."
    ),
    llm=llm,
    max_iter=1,
    allow_delegation=False
)

# =========================
# Risk Assessor Agent
# =========================
risk_assessor = Agent(
    role="Financial Risk Analyst",
    goal=(
        "Assess financial and market risks present in the document "
        "based on financial indicators and business performance."
    ),
    verbose=True,
    backstory=(
        "You specialize in financial risk modeling, volatility analysis, "
        "and credit risk evaluation across industries."
    ),
    llm=llm,
    max_iter=1,
    allow_delegation=False
)
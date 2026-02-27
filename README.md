# Financial Document Analyzer (CrewAI Debug Challenge)

## Overview
This project is a fixed and optimized version of the CrewAI-based Financial Document Analyzer provided in the VWO AI Internship Debug Challenge.

The system analyzes uploaded financial PDF documents and generates structured financial insights using AI agents through a FastAPI API.

---

## Bugs Identified and Fixed

### Deterministic Bugs
- Incorrect LLM initialization (llm = llm)
- Wrong parameter usage (tool → tools)
- Invalid PDF loader reference
- Import mismatches (task vs tasks)
- FastAPI runtime bug (if name == "main")
- Agent–tool wiring errors
- Missing environment configuration

### Prompt Issues
- Agents instructed to hallucinate data
- Non-deterministic task descriptions
- Irrelevant financial recommendations
- Lack of structured analysis steps

All prompts were rewritten to enforce factual financial analysis based on document content.

---

## Tech Stack
- Python
- CrewAI
- FastAPI
- Uvicorn
- crewai-tools (PDFSearchTool)
- OpenAI API

---

## Setup Instructions

Clone repository:

git clone <repo_url>
cd financial-document-analyzer

Install dependencies:

pip install -r requirements.txt

Create .env file:

OPENAI_API_KEY=your_api_key_here

Run API server:

python -m uvicorn main:app --reload

---

## API Usage

### Endpoint
POST /analyze

### Request
- file : financial PDF document  
- query : analysis question  

Example query:
What is the financial health of this company?

### Response
{
  "status": "success",
  "analysis": "Financial insights generated from the document..."
}

---

## Improvements Over Original Code
- Fixed all deterministic runtime errors
- Rewrote misleading prompts
- Implemented proper PDF reading tool
- Stabilized CrewAI agent pipeline
- Integrated FastAPI endpoint
- Added environment-based configuration
- Clean modular project structure

---

## Author
<Mrunmai Ravindra Tippat>  
B.Tech Computer Science Engineering
Walchand Institute of Technology, Solapur
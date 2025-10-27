#!/usr/bin/env python3
"""
Simple Contract Compliance Checker
Extends dereg/pdf_analyzer.py for DoD contract review

Usage:
    poetry run python contracts/contract_check.py path/to/contract.pdf
"""

import sys
import pdfplumber
from anthropic import Anthropic
from pathlib import Path
import os
from dotenv import load_dotenv
import json

load_dotenv()

# Basic contract review prompt
CONTRACT_REVIEW_PROMPT = """You are an expert DoD contracting officer reviewing a contract for compliance.

Analyze this contract excerpt and identify issues in these categories:

1. MISSING MANDATORY CLAUSES
   Common required clauses:
   - 52.212-4 (Contract Terms and Conditions - Commercial Items)
   - 52.212-5 (Contract Terms and Conditions Required To Implement Statutes)
   - 52.204-7 (System for Award Management)
   - 52.215-2 (Audit and Records - Negotiation)
   
2. OUTDATED CLAUSES
   Check if clause dates are current (2023-2024 versions)
   
3. VAGUE DELIVERABLES
   Flag unclear language: "as needed", "TBD", "appropriate", "sufficient"
   
4. PRICING ISSUES
   - Missing labor rates or burden calculations
   - Vague pricing terms
   - Missing basis of estimate
   
5. PERIOD OF PERFORMANCE
   Check for clear start/end dates

OUTPUT FORMAT (JSON):
{
  "summary": "1-2 sentence overview of contract health",
  "issues": [
    {
      "category": "Missing Clause | Outdated Clause | Vague Deliverable | Pricing | Other",
      "description": "Specific issue found",
      "citation": "FAR clause reference if applicable",
      "severity": "High | Medium | Low",
      "recommendation": "How to fix it"
    }
  ],
  "confidence": "High | Medium | Low"
}

Be concise but thorough. Only flag real issues, not potential ones.
"""


def extract_text_from_pdf(pdf_path: str, max_pages: int = 50) -> str:
    """Extract text from PDF, limiting to first N pages for speed"""
    text_parts = []
    
    with pdfplumber.open(pdf_path) as pdf:
        num_pages = min(len(pdf.pages), max_pages)
        
        for i in range(num_pages):
            page_text = pdf.pages[i].extract_text()
            if page_text:
                text_parts.append(page_text)
        
        if len(pdf.pages) > max_pages:
            text_parts.append(f"\n\n[Note: Only analyzed first {max_pages} of {len(pdf.pages)} pages]")
    
    return "\n\n".join(text_parts)


def analyze_contract(contract_text: str) -> dict:
    """Send contract to Claude for analysis"""
    client = Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))
    
    # Truncate if too long (keep under 100K tokens ~400K chars)
    if len(contract_text) > 400000:
        contract_text = contract_text[:400000] + "\n\n[TEXT TRUNCATED DUE TO LENGTH]"
    
    prompt = f"{CONTRACT_REVIEW_PROMPT}\n\nCONTRACT TEXT:\n{contract_text}"
    
    try:
        message = client.messages.create(
            model="claude-sonnet-4-20250514",
            max_tokens=4096,
            messages=[{"role": "user", "content": prompt}]
        )
        
        response_text = message.content[0].text
        
        # Try to parse as JSON
        try:
            result = json.loads(response_text)
        except json.JSONDecodeError:
            # If not valid JSON, wrap it
            result = {
                "summary": "Analysis completed",
                "raw_response": response_text,
                "issues": [],
                "confidence": "Medium"
            }
        
        # Add metadata
        result["tokens_used"] = message.usage.input_tokens + message.usage.output_tokens
        result["cost_estimate"] = (
            message.usage.input_tokens * 0.000003 + 
            message.usage.output_tokens * 0.000015
        )
        
        return result
        
    except Exception as e:
        return {
            "error": str(e),
            "summary": "Analysis failed",
            "issues": [],
            "confidence": "Low"
        }


def format_output(result: dict, contract_path: str) -> str:
    """Format analysis results for display"""
    output = []
    output.append("=" * 80)
    output.append(f"CONTRACT ANALYSIS: {Path(contract_path).name}")
    output.append("=" * 80)
    output.append("")
    
    if "error" in result:
        output.append(f"ERROR: {result['error']}")
        return "\n".join(output)
    
    output.append(f"SUMMARY: {result.get('summary', 'N/A')}")
    output.append(f"CONFIDENCE: {result.get('confidence', 'N/A')}")
    output.append(f"COST: ${result.get('cost_estimate', 0):.4f}")
    output.append("")
    
    issues = result.get('issues', [])
    if issues:
        output.append(f"ISSUES FOUND ({len(issues)}):")
        output.append("-" * 80)
        
        for i, issue in enumerate(issues, 1):
            output.append(f"\n{i}. [{issue.get('severity', 'Unknown')}] {issue.get('category', 'Unknown')}")
            output.append(f"   Description: {issue.get('description', 'N/A')}")
            
            if issue.get('citation'):
                output.append(f"   Citation: {issue['citation']}")
            
            if issue.get('recommendation'):
                output.append(f"   Fix: {issue['recommendation']}")
    else:
        output.append("No issues found (or response format error)")
    
    if "raw_response" in result:
        output.append("\n" + "=" * 80)
        output.append("RAW RESPONSE (parsing failed):")
        output.append(result["raw_response"])
    
    output.append("\n" + "=" * 80)
    
    return "\n".join(output)


def main():
    if len(sys.argv) < 2:
        print("Usage: python contract_check.py <contract.pdf>")
        sys.exit(1)
    
    contract_path = sys.argv[1]
    
    if not os.path.exists(contract_path):
        print(f"Error: File not found: {contract_path}")
        sys.exit(1)
    
    print(f"Analyzing contract: {contract_path}")
    print("Extracting text from PDF...")
    
    contract_text = extract_text_from_pdf(contract_path)
    print(f"Extracted {len(contract_text)} characters")
    
    print("Sending to Claude for analysis...")
    result = analyze_contract(contract_text)
    
    output = format_output(result, contract_path)
    print(output)
    
    # Save to file
    output_file = Path(contract_path).stem + "_analysis.txt"
    with open(output_file, "w") as f:
        f.write(output)
    
    print(f"\nAnalysis saved to: {output_file}")


if __name__ == "__main__":
    main()

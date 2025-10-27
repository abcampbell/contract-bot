#!/usr/bin/env python3
"""
DOGE Contract Efficiency Scorer
Department of Government Efficiency (DOGE) focused contract evaluation

Analyzes government contracts for:
- Fraud, Waste, and Abuse indicators
- Competition issues (sole source, non-competitive processes)
- Duplicative work
- Best practice violations

Provides a 1-10 efficiency score with specific recommendations.

Usage:
    poetry run python contract_doge_scorer.py path/to/contract.pdf
"""

import sys
import pdfplumber
from anthropic import Anthropic
from pathlib import Path
import os
from dotenv import load_dotenv
import json

load_dotenv()

# DOGE-focused contract evaluation prompt
DOGE_EVALUATION_PROMPT = """You are a Department of Government Efficiency (DOGE) auditor evaluating a federal contract for efficiency, competition, and fraud/waste/abuse indicators.

Analyze this contract and provide a comprehensive assessment in the following areas:

**1. FRAUD, WASTE, AND ABUSE INDICATORS**
Look for:
- Inflated pricing or unreasonable markups
- Vague scope of work that allows billing for unnecessary activities
- Missing deliverables or unmeasurable outcomes
- Insufficient oversight mechanisms
- Conflicts of interest or self-dealing language
- Payment terms that favor the contractor unfairly

**2. COMPETITION AND SOLE SOURCE ISSUES**
Evaluate:
- Was this contract competed? Is there justification for sole source?
- Are requirements written to favor a specific contractor?
- Are there artificial barriers to competition (proprietary systems, unnecessary quals)?
- Could this work be competed in the future?
- Is the period of performance too long without re-competition?

**3. DUPLICATIVE WORK**
Identify:
- Work that duplicates existing government capabilities
- Overlap with other known contracts or programs
- Services that could be consolidated
- Multiple contractors doing similar work
- Build vs buy decisions that seem inefficient

**4. BEST PRACTICE VIOLATIONS**
Check for:
- Missing or outdated FAR clauses
- Vague deliverables ("as needed", "TBD", "support")
- Unclear pricing structure or missing cost breakdowns
- Poorly defined period of performance
- Lack of performance metrics or quality standards
- Missing contractor responsibilities or government rights

**OUTPUT FORMAT (JSON):**
{
  "efficiency_score": <1-10, where 10 is most efficient, 1 is waste/fraud concern>,
  "score_justification": "2-3 sentence explanation of the overall score",
  "findings": {
    "fraud_waste_abuse": [
      {
        "severity": "Critical | High | Medium | Low",
        "finding": "Specific issue identified",
        "evidence": "Quote or reference from contract",
        "risk": "Explanation of why this matters"
      }
    ],
    "competition_issues": [
      {
        "severity": "Critical | High | Medium | Low",
        "finding": "Specific issue identified",
        "evidence": "Quote or reference from contract",
        "recommendation": "How to improve competition"
      }
    ],
    "duplicative_work": [
      {
        "severity": "Critical | High | Medium | Low",
        "finding": "Specific issue identified",
        "evidence": "Quote or reference from contract",
        "alternative": "More efficient approach"
      }
    ],
    "best_practice_violations": [
      {
        "severity": "Critical | High | Medium | Low",
        "finding": "Specific issue identified",
        "evidence": "Quote or reference from contract",
        "fix": "How to correct it"
      }
    ]
  },
  "red_flags": [
    "Critical issues that require immediate attention"
  ],
  "positive_aspects": [
    "Things this contract does well"
  ],
  "recommendations": [
    "Specific actions to improve efficiency (prioritized)"
  ],
  "confidence": "High | Medium | Low"
}

**SCORING GUIDANCE:**
- 9-10: Exemplary contract - competitive, clear deliverables, good oversight, reasonable pricing
- 7-8: Good contract - minor issues but fundamentally sound
- 5-6: Adequate - several concerns but contract is acceptable with improvements
- 3-4: Poor - significant waste/efficiency issues, needs major revision
- 1-2: Critical - potential fraud/abuse indicators, recommend termination or investigation

Be thorough but fair. Only flag real issues with evidence. If something is done well, acknowledge it.
"""


def extract_text_from_pdf(pdf_path: str, max_pages: int = 100) -> str:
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


def evaluate_contract(contract_text: str) -> dict:
    """Send contract to Claude for DOGE evaluation"""
    client = Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

    # Truncate if too long (keep under 100K tokens ~400K chars)
    if len(contract_text) > 400000:
        contract_text = contract_text[:400000] + "\n\n[TEXT TRUNCATED DUE TO LENGTH]"

    prompt = f"{DOGE_EVALUATION_PROMPT}\n\nCONTRACT TEXT:\n{contract_text}"

    try:
        message = client.messages.create(
            model="claude-sonnet-4-20250514",
            max_tokens=8192,
            messages=[{"role": "user", "content": prompt}]
        )

        response_text = message.content[0].text

        # Try to parse as JSON
        try:
            result = json.loads(response_text)
        except json.JSONDecodeError:
            # If not valid JSON, wrap it
            result = {
                "efficiency_score": 5,
                "score_justification": "Analysis completed but response format error",
                "raw_response": response_text,
                "findings": {
                    "fraud_waste_abuse": [],
                    "competition_issues": [],
                    "duplicative_work": [],
                    "best_practice_violations": []
                },
                "red_flags": [],
                "positive_aspects": [],
                "recommendations": [],
                "confidence": "Low"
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
            "efficiency_score": 0,
            "score_justification": "Analysis failed",
            "findings": {
                "fraud_waste_abuse": [],
                "competition_issues": [],
                "duplicative_work": [],
                "best_practice_violations": []
            },
            "red_flags": [],
            "positive_aspects": [],
            "recommendations": [],
            "confidence": "Low"
        }


def format_output(result: dict, contract_path: str) -> str:
    """Format evaluation results for display"""
    output = []
    output.append("=" * 80)
    output.append("DOGE CONTRACT EFFICIENCY EVALUATION")
    output.append(f"Contract: {Path(contract_path).name}")
    output.append("=" * 80)
    output.append("")

    if "error" in result:
        output.append(f"ERROR: {result['error']}")
        return "\n".join(output)

    # Score and summary
    score = result.get('efficiency_score', 0)
    score_bar = "█" * score + "░" * (10 - score)
    output.append(f"EFFICIENCY SCORE: {score}/10  [{score_bar}]")
    output.append("")
    output.append(f"JUSTIFICATION: {result.get('score_justification', 'N/A')}")
    output.append(f"CONFIDENCE: {result.get('confidence', 'N/A')}")
    output.append(f"ANALYSIS COST: ${result.get('cost_estimate', 0):.4f}")
    output.append("")

    # Red flags (most important)
    red_flags = result.get('red_flags', [])
    if red_flags:
        output.append("CRITICAL RED FLAGS:")
        output.append("-" * 80)
        for i, flag in enumerate(red_flags, 1):
            output.append(f"  {i}. {flag}")
        output.append("")

    # Findings by category
    findings = result.get('findings', {})

    categories = [
        ('fraud_waste_abuse', 'FRAUD, WASTE & ABUSE INDICATORS'),
        ('competition_issues', 'COMPETITION & SOLE SOURCE ISSUES'),
        ('duplicative_work', 'DUPLICATIVE WORK'),
        ('best_practice_violations', 'BEST PRACTICE VIOLATIONS')
    ]

    for key, title in categories:
        items = findings.get(key, [])
        if items:
            output.append(title)
            output.append("-" * 80)
            for i, item in enumerate(items, 1):
                severity = item.get('severity', 'Unknown')
                finding = item.get('finding', 'N/A')
                evidence = item.get('evidence', 'No evidence provided')

                output.append(f"\n{i}. [{severity}] {finding}")
                output.append(f"   Evidence: {evidence}")

                # Add category-specific fields
                if 'risk' in item:
                    output.append(f"   Risk: {item['risk']}")
                if 'recommendation' in item:
                    output.append(f"   Recommendation: {item['recommendation']}")
                if 'alternative' in item:
                    output.append(f"   Alternative: {item['alternative']}")
                if 'fix' in item:
                    output.append(f"   Fix: {item['fix']}")

            output.append("")

    # Positive aspects
    positives = result.get('positive_aspects', [])
    if positives:
        output.append("POSITIVE ASPECTS:")
        output.append("-" * 80)
        for i, positive in enumerate(positives, 1):
            output.append(f"  {i}. {positive}")
        output.append("")

    # Recommendations
    recommendations = result.get('recommendations', [])
    if recommendations:
        output.append("RECOMMENDATIONS (PRIORITIZED):")
        output.append("-" * 80)
        for i, rec in enumerate(recommendations, 1):
            output.append(f"  {i}. {rec}")
        output.append("")

    # Raw response if JSON parsing failed
    if "raw_response" in result:
        output.append("=" * 80)
        output.append("RAW RESPONSE (JSON parsing failed):")
        output.append("-" * 80)
        output.append(result["raw_response"])
        output.append("")

    output.append("=" * 80)

    return "\n".join(output)


def main():
    if len(sys.argv) < 2:
        print("Usage: python contract_doge_scorer.py <contract.pdf|contract.txt>")
        print("\nThis script evaluates government contracts for efficiency using")
        print("Department of Government Efficiency (DOGE) criteria:")
        print("  - Fraud, Waste & Abuse indicators")
        print("  - Competition issues")
        print("  - Duplicative work")
        print("  - Best practice violations")
        print("\nOutputs a 1-10 efficiency score with specific findings.")
        sys.exit(1)

    contract_path = sys.argv[1]

    if not os.path.exists(contract_path):
        print(f"Error: File not found: {contract_path}")
        sys.exit(1)

    print(f"Analyzing contract: {contract_path}")
    print("Focus areas: Fraud/Waste/Abuse, Competition, Duplication, Best Practices")
    print("")

    # Check file type
    if contract_path.endswith('.txt'):
        print("Reading text file...")
        with open(contract_path, 'r', encoding='utf-8') as f:
            contract_text = f.read()
    else:
        print("Extracting text from PDF...")
        contract_text = extract_text_from_pdf(contract_path)

    print(f"Extracted {len(contract_text)} characters")

    print("Sending to Claude for DOGE evaluation...")
    print("(This may take 30-60 seconds depending on contract length)")
    print("")

    result = evaluate_contract(contract_text)

    output = format_output(result, contract_path)

    # Print with Unicode handling for Windows console
    try:
        print(output)
    except UnicodeEncodeError:
        print(output.encode('ascii', 'replace').decode('ascii'))

    # Save to file
    output_file = Path(contract_path).stem + "_doge_evaluation.txt"
    with open(output_file, "w", encoding="utf-8") as f:
        f.write(output)

    print(f"\nEvaluation saved to: {output_file}")

    # Print score one more time for visibility
    score = result.get('efficiency_score', 0)
    print(f"\nFINAL EFFICIENCY SCORE: {score}/10")

    if score <= 3:
        print("WARNING - CRITICAL: This contract has significant efficiency concerns")
    elif score <= 5:
        print("WARNING: This contract needs improvements")
    elif score <= 7:
        print("ACCEPTABLE: Contract is adequate but could be improved")
    else:
        print("GOOD: This contract demonstrates efficient practices")


if __name__ == "__main__":
    main()

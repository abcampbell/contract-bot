# DOGE Contract Efficiency Scorer - MVP

## What It Does

Analyzes government contracts through a **Department of Government Efficiency (DOGE)** lens and provides:

1. **1-10 Efficiency Score** (visual bar graph)
2. **Specific findings** in 4 critical areas:
   - 💰 **Fraud, Waste & Abuse** indicators
   - 🏆 **Competition issues** (sole source, non-competitive)
   - 📋 **Duplicative work** (redundant efforts)
   - 📏 **Best practice violations** (FAR compliance, vague terms)
3. **Red flags** that require immediate attention
4. **Positive aspects** (what the contract does well)
5. **Prioritized recommendations** for improvement
6. **Cost tracking** (~$0.03-0.10 per contract)

---

## Quick Start (2 minutes)

### 1. Install Dependencies

```bash
cd contract.bot

# If using Poetry (recommended)
poetry add anthropic pdfplumber python-dotenv

# Or with pip
pip install anthropic pdfplumber python-dotenv
```

### 2. Set Up API Key

```bash
# Create .env file
echo "ANTHROPIC_API_KEY=your_key_here" > .env
```

### 3. Run on a Contract

```bash
# With Poetry
poetry run python contract_doge_scorer.py path/to/contract.pdf

# With regular Python
python contract_doge_scorer.py path/to/contract.pdf
```

### 4. Review Results

- Prints to console with color-coded severity levels
- Saves to `contract_name_doge_evaluation.txt`
- Shows efficiency score: 1-10 (10 = most efficient)

---

## Example Output

```
================================================================================
DOGE CONTRACT EFFICIENCY EVALUATION
Contract: sample_contract.pdf
================================================================================

EFFICIENCY SCORE: 4/10  [████░░░░░░]

JUSTIFICATION: Contract shows significant efficiency concerns with sole source
justification weakness, vague deliverables, and missing competition. Pricing
structure is unclear and lacks proper FAR clause documentation.

CONFIDENCE: High
ANALYSIS COST: $0.0456

🚨 CRITICAL RED FLAGS:
--------------------------------------------------------------------------------
  1. Sole source award without adequate market research documentation
  2. Deliverables described as "support as needed" with no measurable outcomes
  3. Period of performance extends 5 years without re-competition clause

💰 FRAUD, WASTE & ABUSE INDICATORS
--------------------------------------------------------------------------------

1. [High] Vague Scope Allowing Excessive Billing
   Evidence: Section 3.2 states "Contractor shall provide support as needed"
   Risk: No measurable deliverables allows contractor to bill for any activity

2. [Medium] Missing Oversight Mechanisms
   Evidence: No quality assurance surveillance plan referenced
   Risk: Government cannot effectively monitor contractor performance or costs

🏆 COMPETITION & SOLE SOURCE ISSUES
--------------------------------------------------------------------------------

1. [Critical] Weak Sole Source Justification
   Evidence: Section 1.1 - "Only contractor capable" without market research
   Recommendation: Conduct market research to identify potential competitors

2. [High] Long Period Without Re-competition
   Evidence: 5-year period of performance with 5 option years (potential 10 years)
   Recommendation: Limit to 3 years with mandatory re-competition

📋 DUPLICATIVE WORK
--------------------------------------------------------------------------------

1. [Medium] Potential Overlap with Existing Capabilities
   Evidence: IT support services similar to existing GSA contract
   Alternative: Leverage existing enterprise IT contract instead

📏 BEST PRACTICE VIOLATIONS
--------------------------------------------------------------------------------

1. [High] Missing FAR Clauses
   Evidence: 52.212-4 (Contract Terms - Commercial Items) not found
   Fix: Add current version of FAR 52.212-4 dated NOV 2023

2. [High] Undefined Deliverables
   Evidence: Section 3.0 uses "as needed", "TBD", "appropriate"
   Fix: Define specific deliverables with acceptance criteria

✅ POSITIVE ASPECTS:
--------------------------------------------------------------------------------
  1. Contract includes pricing caps to limit cost growth
  2. Payment terms are standard Net 30 with proper invoicing requirements

💡 RECOMMENDATIONS (PRIORITIZED):
--------------------------------------------------------------------------------
  1. Conduct market research and re-compete this requirement
  2. Define specific, measurable deliverables with acceptance criteria
  3. Add required FAR clauses and update to current versions
  4. Implement quality assurance surveillance plan
  5. Reduce period of performance to 3 years with re-competition

================================================================================

FINAL EFFICIENCY SCORE: 4/10
⚠️  WARNING: This contract needs improvements
```

---

## Scoring Guide

| Score | Interpretation | Meaning |
|-------|---------------|---------|
| **9-10** | ✅ EXEMPLARY | Competitive, clear deliverables, good oversight, reasonable pricing |
| **7-8** | ✅ GOOD | Minor issues but fundamentally sound |
| **5-6** | ℹ️ ACCEPTABLE | Several concerns but acceptable with improvements |
| **3-4** | ⚠️ WARNING | Significant waste/efficiency issues, needs major revision |
| **1-2** | 🚨 CRITICAL | Potential fraud/abuse indicators, recommend investigation |

---

## What Gets Evaluated

### 1. Fraud, Waste & Abuse Indicators
- Inflated pricing or unreasonable markups
- Vague scope allowing unnecessary billing
- Missing deliverables or unmeasurable outcomes
- Insufficient oversight mechanisms
- Conflicts of interest
- Unfair payment terms

### 2. Competition Issues
- Sole source vs. competitive awards
- Requirements written to favor specific contractors
- Artificial barriers to competition
- Excessive period of performance without re-competition
- Market research adequacy

### 3. Duplicative Work
- Work duplicating existing government capabilities
- Overlap with other contracts/programs
- Consolidation opportunities
- Multiple contractors doing similar work
- Inefficient build vs. buy decisions

### 4. Best Practice Violations
- Missing or outdated FAR clauses
- Vague deliverables ("as needed", "TBD", "support")
- Unclear pricing structure
- Missing cost breakdowns
- Poorly defined period of performance
- Lack of performance metrics

---

## Cost Tracking

- **~$0.03-0.10** per contract analysis
- Uses Claude Sonnet 4.0 (latest model)
- Token usage shown in output
- Well within demonstration budgets

---

## Integration Options

### Option 1: Standalone Tool (Current)
```bash
python contract_doge_scorer.py contract.pdf
```

### Option 2: Batch Processing
```bash
# Analyze multiple contracts
for contract in contracts/*.pdf; do
    poetry run python contract_doge_scorer.py "$contract"
done
```

### Option 3: Integrate with Unclass Dereg Project
```bash
# Copy to unclass repo
cp contract_doge_scorer.py unclass/dereg/

# Run within their Poetry environment
cd unclass
poetry run python -m dereg.contract_doge_scorer contract.pdf
```

### Option 4: Web Interface (Future)
Add to unclass Streamlit app:
- Upload contract
- View efficiency score
- Export findings
- Compare contracts

---

## Next Steps After Demo

Based on contracting officer feedback, you might add:

### If COs want more analysis:
- Compare to similar contracts in database
- Track trends over time (scores improving?)
- Benchmark against agency averages
- Historical price comparison

### If COs want better integration:
- Integration with contract management systems
- Batch processing with results dashboard
- Automated alerts for low-scoring contracts
- Export to Excel/PDF for reports

### If COs want more features:
- Clause library with auto-suggestions
- Generate PWS/SOW improvements
- Cost estimating relationships (CERs)
- Market research automation

**But only build what COs actually request after using the MVP.**

---

## Differences from Original contract_check.py

| Feature | contract_check.py | contract_doge_scorer.py |
|---------|------------------|------------------------|
| **Focus** | FAR compliance | DOGE efficiency lens |
| **Output** | List of issues | 1-10 score + findings |
| **Categories** | 5 compliance areas | 4 DOGE priority areas |
| **Score** | None | Visual 1-10 with bar |
| **Red Flags** | None | Critical issues highlighted |
| **Recommendations** | Generic fixes | Prioritized action items |
| **Perspective** | Contracting officer | Government efficiency auditor |

---

## Why This MVP Works

1. **Simple to demo**: Single command, clear output
2. **DOGE-aligned**: Focuses on fraud, waste, abuse, competition
3. **Actionable**: Specific recommendations, not just problems
4. **Fast**: 30-60 seconds per contract
5. **Cheap**: ~$0.05 per analysis
6. **Quantified**: 1-10 score is easy to understand
7. **Evidence-based**: Cites contract text for findings

---

## Demo Script (5 minutes)

1. **Show the command** (15 seconds)
   ```bash
   poetry run python contract_doge_scorer.py sample_contract.pdf
   ```

2. **Highlight the score** (30 seconds)
   - "This contract scored 4/10 - significant concerns"
   - Show visual bar graph

3. **Review red flags** (60 seconds)
   - Point to 2-3 critical issues
   - Show evidence from contract

4. **Show findings by category** (90 seconds)
   - Fraud/waste indicators
   - Competition issues
   - Duplicative work
   - Best practices

5. **Review recommendations** (60 seconds)
   - Prioritized list of fixes
   - Concrete actions

6. **Ask for feedback** (60 seconds)
   - "Does this help you?"
   - "What would make this more useful?"
   - "Would you use this?"

**Total: 5 minutes + Q&A**

---

## Troubleshooting

**"No module named anthropic"**
```bash
poetry add anthropic pdfplumber python-dotenv
```

**"ANTHROPIC_API_KEY not found"**
```bash
echo "ANTHROPIC_API_KEY=your_key_here" > .env
```

**"PDF extraction failed"**
- Some scanned PDFs need OCR first
- Try a different contract PDF
- Check if file is corrupted

**"Response not in JSON format"**
- Script handles this automatically
- Results wrapped in raw_response field
- Re-run usually fixes it

**"Score seems wrong"**
- Claude analyzes based on evidence in contract
- Review findings to understand score
- Score is subjective but evidence-based

---

## Files Created

```
contract.bot/
├── contract_doge_scorer.py          # Main MVP script
├── DOGE_SCORER_README.md           # This file
├── contract_check.py               # Original compliance checker
├── GETTING_STARTED.md              # Original quick start
└── COMPARISON.md                   # Sprint vs enterprise approach
```

---

## What's Next?

1. **Test with 2-3 real contracts**
2. **Demo to a friendly CO**
3. **Collect feedback**: What works? What's missing?
4. **Iterate based on actual needs**
5. **Only add complexity if COs request it**

The MVP is ready. Let's see if it solves a real problem.

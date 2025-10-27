# Contract Checker - Get Started Today

## Quick Start (5 minutes)

### 1. Set up in your dereg project
```bash
cd /path/to/dereg

# Create contracts directory
mkdir -p contracts

# Copy the script
cp /path/to/contract_check.py contracts/

# Make sure you have API key in .env
echo "ANTHROPIC_API_KEY=your_key_here" >> .env
```

### 2. Run it on a contract
```bash
poetry run python contracts/contract_check.py path/to/sample_contract.pdf
```

### 3. View results
- Prints to console
- Saves to `sample_contract_analysis.txt`

---

## What It Does

Checks contracts for:
1. **Missing FAR clauses** (52.212-4, 52.212-5, etc.)
2. **Outdated clause dates** (flags anything pre-2023)
3. **Vague deliverables** ("as needed", "TBD")
4. **Pricing issues** (missing rates, unclear structure)
5. **Period of performance problems**

---

## Example Output

```
================================================================================
CONTRACT ANALYSIS: sample_contract.pdf
================================================================================

SUMMARY: Contract has 3 compliance issues requiring attention
CONFIDENCE: High
COST: $0.0234

ISSUES FOUND (3):
--------------------------------------------------------------------------------

1. [High] Missing Clause
   Description: Required clause 52.212-4 (Contract Terms - Commercial Items) not found
   Citation: FAR 52.212-4 - Mandatory for all commercial item acquisitions
   Fix: Add current version of FAR 52.212-4 dated NOV 2023

2. [Medium] Vague Deliverable
   Description: Section 3.2 states "provide support as needed"
   Citation: FAR 12.207 requires specific, measurable deliverables
   Fix: Define specific support activities, hours, and deliverables

3. [Low] Pricing
   Description: Labor rates shown without overhead/burden calculation
   Citation: FAR 15.404-1 requires complete price/cost analysis
   Fix: Break out direct labor, overhead, G&A, and fee separately
```

---

## Customize the Prompt

Edit `contracts/contract_check.py` and modify `CONTRACT_REVIEW_PROMPT` to focus on your COs' top concerns.

---

## Test With Real Contracts

```bash
# Run on multiple contracts
for contract in contracts/test/*.pdf; do
    poetry run python contracts/contract_check.py "$contract"
done

# Compare results to what COs would find manually
# Calculate time saved
```

---

## Next Steps After Demo

Based on CO feedback, you might add:
- Compare to similar contracts (if you have Advana access)
- Check clause currency against latest FAR
- More contract types (IDIQ, BOA, etc.)
- Simple web UI with Streamlit

But **only build what COs actually ask for**.

---

## Troubleshooting

**"No module named anthropic"**
```bash
poetry add anthropic pdfplumber python-dotenv
```

**"PDF extraction failed"**
- Try a different PDF
- Some scanned PDFs need OCR first

**"Response not in JSON format"**
- Claude sometimes returns text instead of JSON
- The script handles this by wrapping it in `raw_response`

---

## Cost Tracking

- ~$0.02-0.05 per contract analysis
- 100 contracts = ~$3
- Well within demo budget

---

## What This Is NOT (Yet)

- ❌ Not connected to Advana
- ❌ Not using vector database for FAR lookup
- ❌ Not a multi-agent system
- ❌ Not production-ready security

**This is a proof-of-concept to get CO feedback. Build complexity only if they want it.**

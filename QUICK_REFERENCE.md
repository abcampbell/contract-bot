# DOGE Contract Scorer - Quick Reference Card

## One-Page Cheat Sheet

### Installation (30 seconds)
```bash
cd contract.bot
poetry add anthropic pdfplumber python-dotenv
echo "ANTHROPIC_API_KEY=your_key_here" > .env
```

### Test Setup (30 seconds)
```bash
python test_setup.py
```

### Analyze a Contract (30 seconds)
```bash
python contract_doge_scorer.py contract.pdf
```

---

## What You Get

```
EFFICIENCY SCORE: 4/10  [████░░░░░░]

🚨 CRITICAL RED FLAGS:
  1. Sole source without justification
  2. Vague deliverables ("support as needed")

💰 FRAUD, WASTE & ABUSE INDICATORS
  - Inflated pricing without justification
  - Missing oversight mechanisms

🏆 COMPETITION ISSUES
  - Non-competitive award
  - No market research

📋 DUPLICATIVE WORK
  - Overlaps with existing contract XYZ

📏 BEST PRACTICE VIOLATIONS
  - Missing FAR 52.212-4
  - Unclear period of performance

💡 RECOMMENDATIONS:
  1. Conduct market research and re-compete
  2. Define specific deliverables
  3. Add required FAR clauses
```

---

## Scoring Guide

| Score | Meaning | Action |
|-------|---------|--------|
| 9-10 | Exemplary | No action needed |
| 7-8 | Good | Minor improvements |
| 5-6 | Acceptable | Several improvements needed |
| 3-4 | Poor | Major revision required |
| 1-2 | Critical | Consider termination/investigation |

---

## Files You Have

| File | Purpose | When to Use |
|------|---------|-------------|
| `contract_doge_scorer.py` | DOGE efficiency analysis | Executive briefings, audits |
| `contract_check.py` | FAR compliance check | Pre-award legal review |
| `test_setup.py` | Verify installation | First time setup |

---

## Common Commands

```bash
# Single contract
python contract_doge_scorer.py contract.pdf

# Batch processing
for f in contracts/*.pdf; do python contract_doge_scorer.py "$f"; done

# Test setup
python test_setup.py

# View results
cat contract_name_doge_evaluation.txt
```

---

## Output Files

- `contract_name_doge_evaluation.txt` - Full analysis report
- Console output - Same content, formatted

---

## Cost

- ~$0.03-0.10 per contract
- 10 contracts = ~$0.50
- 100 contracts = ~$5.00
- 1,000 contracts = ~$40.00

---

## Troubleshooting

| Problem | Solution |
|---------|----------|
| "No module named anthropic" | `poetry add anthropic` |
| "API key not found" | Create `.env` with `ANTHROPIC_API_KEY=...` |
| "PDF extraction failed" | Check PDF is valid, not scanned |
| "Score seems wrong" | Review findings for evidence |

---

## Demo Script (5 minutes)

```
1. Show command:
   $ python contract_doge_scorer.py sample.pdf

2. Point to score:
   "This contract scored 4/10 - significant concerns"

3. Highlight red flags:
   "Three critical issues requiring immediate attention"

4. Show evidence:
   "Contract text says 'support as needed' - allows unlimited billing"

5. Show recommendations:
   "Here's how to fix it, in priority order"

6. Ask questions:
   "Would this help you? What's missing?"
```

---

## Four Priority Areas

1. **💰 Fraud, Waste & Abuse**
   - Inflated pricing, vague scope, missing oversight

2. **🏆 Competition Issues**
   - Sole source, barriers to competition, no re-compete

3. **📋 Duplicative Work**
   - Overlaps with existing contracts/capabilities

4. **📏 Best Practices**
   - Missing FAR clauses, vague deliverables, unclear pricing

---

## When to Use Each Tool

**DOGE Scorer:** Efficiency + waste detection (executives)
**Compliance Checker:** Legal + FAR compliance (COs)
**Unclass Dereg:** Policy reform at scale (analysts)

---

## Success Indicators

✓ CO understands output in 30 seconds
✓ CO identifies useful findings
✓ CO asks to run on more contracts
✓ Findings lead to improvements

---

## Next Steps

1. ✓ Setup complete
2. ✓ Tools ready
3. → Test on 2-3 contracts
4. → Demo to CO
5. → Collect feedback
6. → Iterate

---

## Key Files to Read

1. `SUMMARY.md` - Full project overview
2. `DOGE_SCORER_README.md` - Complete usage guide
3. `TOOL_COMPARISON.md` - Compare all tools

---

## Support

Run into issues?
1. `python test_setup.py` - Verify setup
2. Check `DOGE_SCORER_README.md` - Troubleshooting section
3. Review prompt in script if tuning needed

---

## Remember

This is a **screening tool**, not a replacement for human review.
Think of it as a "spell checker" for contracts - it catches common issues quickly.

---

**Ready to analyze your first contract? Run:**
```bash
python contract_doge_scorer.py your_contract.pdf
```

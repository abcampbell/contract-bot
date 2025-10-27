# DOGE Contract Analysis System

> **Department of Government Efficiency (DOGE) focused contract evaluation tools**

Analyze government contracts for fraud, waste, abuse, and competition issues with AI-powered efficiency scoring.

---

## 🚀 Quick Start (30 seconds)

```bash
# 1. Install dependencies
poetry add anthropic pdfplumber python-dotenv

# 2. Set API key
echo "ANTHROPIC_API_KEY=your_key_here" > .env

# 3. Analyze a contract
python contract_doge_scorer.py contract.pdf
```

**Output:** 1-10 efficiency score + specific findings + recommendations

---

## 📊 What You Get

```
EFFICIENCY SCORE: 4/10  [████░░░░░░]

🚨 CRITICAL RED FLAGS:
  • Sole source without adequate justification
  • Vague deliverables ("support as needed")
  • 5-year period without re-competition

💰 FRAUD, WASTE & ABUSE: 2 issues found
🏆 COMPETITION ISSUES: 3 issues found
📋 DUPLICATIVE WORK: 1 issue found
📏 BEST PRACTICE VIOLATIONS: 4 issues found

💡 RECOMMENDATIONS:
  1. Conduct market research and re-compete
  2. Define specific, measurable deliverables
  3. Add required FAR clauses
  ...
```

---

## 📁 Files in This Project

### **Main Tools** (Ready to Use)
- **`contract_doge_scorer.py`** - DOGE efficiency scorer with 1-10 rating ⭐ **NEW MVP**
- **`contract_check.py`** - FAR compliance checker for legal review
- **`test_setup.py`** - Verify your environment is ready

### **Documentation** (Read These)
- **`SUMMARY.md`** - 📘 **START HERE** - Complete project overview
- **`DOGE_SCORER_README.md`** - Full usage guide for DOGE scorer
- **`QUICK_REFERENCE.md`** - One-page cheat sheet
- **`TOOL_COMPARISON.md`** - Compare all 3 tools available
- **`ARCHITECTURE.md`** - System design and data flow
- **`GETTING_STARTED.md`** - Original compliance checker guide
- **`COMPARISON.md`** - MVP vs enterprise philosophy

### **External Resources**
- **`unclass/`** - Forked DoD directive analysis system (dereg)

---

## 🎯 Three Tools, Three Purposes

| Tool | Purpose | Output | Best For |
|------|---------|--------|----------|
| **DOGE Scorer** | Efficiency & waste | 1-10 score + findings | Executives, audits |
| **Compliance Checker** | FAR compliance | Issue list | COs, legal review |
| **Unclass Dereg** | Policy reform | CSV analysis | Directive analysis |

---

## 📖 Documentation Guide

**New to this project?**
1. Read `SUMMARY.md` - Understand what we built and why
2. Run `python test_setup.py` - Verify your environment
3. Try `python contract_doge_scorer.py sample.pdf` - Analyze a contract
4. Read `DOGE_SCORER_README.md` - Learn all features

**Need quick help?**
- `QUICK_REFERENCE.md` - One-page cheat sheet with common commands

**Want to understand the system?**
- `ARCHITECTURE.md` - Technical design and data flow
- `TOOL_COMPARISON.md` - Compare available tools

**Preparing a demo?**
- `SUMMARY.md` has a 5-minute demo script
- `DOGE_SCORER_README.md` has example output

**Working on the compliance checker?**
- `GETTING_STARTED.md` - Original quick start guide
- `contract_check.py` - FAR compliance focused

**Understanding the philosophy?**
- `COMPARISON.md` - Why MVP approach vs enterprise build

---

## 💡 Key Features

### DOGE Contract Scorer (NEW)
- ✅ **1-10 efficiency score** with visual bar graph
- ✅ **Four focus areas**: Fraud/Waste/Abuse, Competition, Duplication, Best Practices
- ✅ **Red flags section** highlights critical issues
- ✅ **Evidence-based** findings cite contract text
- ✅ **Prioritized recommendations** for improvement
- ✅ **Cost tracking** (~$0.03-0.10 per contract)

### Compliance Checker (ORIGINAL)
- ✅ **FAR clause verification** (52.212-4, 52.212-5, etc.)
- ✅ **Outdated clause detection** (pre-2023 versions)
- ✅ **Vague deliverable identification** ("as needed", "TBD")
- ✅ **Pricing structure analysis**
- ✅ **Period of performance review**

### Unclass Dereg (FORKED)
- ✅ **Batch DoD directive analysis**
- ✅ **Web interface** (Streamlit)
- ✅ **Multi-model support** (Claude 3.5/3.7/4.0)
- ✅ **Deregulatory opportunity identification**
- ✅ **Priority ranking system**

---

## 🎬 5-Minute Demo Script

```bash
# 1. Show the tool exists
ls -la contract_doge_scorer.py

# 2. Run on a sample contract
python contract_doge_scorer.py sample_contract.pdf

# 3. Highlight key outputs
# - Efficiency score (e.g., 4/10)
# - Red flags (3 critical issues)
# - Evidence (cites contract text)
# - Recommendations (prioritized)

# 4. Show saved output
cat sample_contract_doge_evaluation.txt

# 5. Ask for feedback
# "Does this help you? What's missing?"
```

**Total time: 5 minutes + Q&A**

---

## 💰 Cost

| Volume | Cost | Use Case |
|--------|------|----------|
| 10 contracts | ~$0.50 | Demo/testing |
| 100 contracts | ~$5.00 | Pilot program |
| 1,000 contracts | ~$40.00 | Production analysis |

**Model:** Claude Sonnet 4.0 (latest, most capable)

---

## 🔧 Troubleshooting

Run the setup test first:
```bash
python test_setup.py
```

This verifies:
- ✓ Dependencies installed
- ✓ API key configured
- ✓ Claude API connection works
- ✓ Analysis logic functional

**Common Issues:**

| Problem | Solution |
|---------|----------|
| "No module named anthropic" | `poetry add anthropic pdfplumber python-dotenv` |
| "API key not found" | Create `.env` with `ANTHROPIC_API_KEY=...` |
| "PDF extraction failed" | Check PDF is valid, not scanned/corrupted |
| "Score seems wrong" | Review findings for evidence and reasoning |

---

## 📚 Use Cases

### Executive Briefing
```bash
# Score 20 contracts, rank by efficiency
for f in contracts/*.pdf; do
    python contract_doge_scorer.py "$f"
done
# Present: "35% of contracts scored below 5/10"
```

### Pre-Award Review
```bash
# Check before signing
python contract_check.py draft_contract.pdf
# Fix issues, then run DOGE scorer
python contract_doge_scorer.py draft_contract.pdf
```

### IG Investigation
```bash
# Get efficiency perspective
python contract_doge_scorer.py suspect_contract.pdf
# Get compliance perspective
python contract_check.py suspect_contract.pdf
# Combine both reports
```

### Portfolio Analysis
```bash
# Analyze all contracts in a directory
# Track scores over time
# Identify worst performers
# Benchmark against averages
```

---

## 🚦 Project Status

**Current Phase:** MVP Complete ✅

```
[✓] 1. Understood the problem (fraud/waste/abuse in contracts)
[✓] 2. Explored existing tools (contract.bot, unclass)
[✓] 3. Designed DOGE-focused MVP
[✓] 4. Built the MVP (contract_doge_scorer.py)
[✓] 5. Created documentation
[ ] 6. Test on 2-3 real contracts ← NEXT STEP
[ ] 7. Demo to contracting officer
[ ] 8. Collect feedback
[ ] 9. Iterate based on feedback
[ ] 10. Scale if successful
```

---

## 🎯 Success Metrics

**Demo Success:**
- ✓ CO understands output in 30 seconds
- ✓ CO sees value in 1-10 score
- ✓ CO identifies useful findings
- ✓ CO asks to run on more contracts

**Pilot Success:**
- ✓ COs use without prompting
- ✓ Findings lead to improvements
- ✓ Time saved vs manual review
- ✓ 5+ COs request access

**Production Success:**
- ✓ Integrated into workflow
- ✓ Contract scores improve over time
- ✓ Documented cost savings
- ✓ Other agencies request access

---

## 🔗 Integration

### Standalone (Current)
```bash
python contract_doge_scorer.py contract.pdf
```

### Batch Processing
```bash
for contract in contracts/*.pdf; do
    python contract_doge_scorer.py "$contract"
done
```

### Integrate with Unclass
```bash
cp contract_doge_scorer.py unclass/dereg/
cd unclass
poetry run python -m dereg.contract_doge_scorer contract.pdf
```

### Future: Web Interface
- Upload contract via browser
- View efficiency score
- Export findings
- Track portfolio over time

---

## 📞 Support

**Questions?**
1. Check `SUMMARY.md` for overview
2. Run `python test_setup.py` to verify setup
3. Read `DOGE_SCORER_README.md` for details
4. Review `QUICK_REFERENCE.md` for common commands

**Need to modify?**
- Edit prompt in `contract_doge_scorer.py` (line 21)
- Adjust scoring guidance (line 54)
- Change output format (line 185)

---

## 📜 License & Usage

**Classification:** Unclassified

**Usage Restrictions:**
- ⚠️ Only use on **unclassified** contracts
- ⚠️ Never send classified data to commercial AI APIs
- ⚠️ This is a screening tool, not a replacement for human review
- ⚠️ Verify findings before taking action

**Philosophy:**
> This is a **Minimum Viable Product**. Build complexity only after validating the core concept with real users. Ship fast, learn fast, iterate fast.

---

## 🎉 Ready to Go!

Your next steps:
```bash
# 1. Verify setup
python test_setup.py

# 2. Analyze a contract
python contract_doge_scorer.py your_contract.pdf

# 3. Review results
cat your_contract_doge_evaluation.txt

# 4. Demo to a CO
# 5. Collect feedback
# 6. Iterate!
```

**Good luck with the demo! 🚀**

---

## 📁 Directory Structure

```
contract.bot/
├── README.md                      # This file - START HERE
├── SUMMARY.md                     # Complete project overview
├── contract_doge_scorer.py        # Main MVP tool ⭐
├── contract_check.py              # Compliance checker
├── test_setup.py                  # Setup verification
├── DOGE_SCORER_README.md          # Full usage guide
├── QUICK_REFERENCE.md             # One-page cheat sheet
├── TOOL_COMPARISON.md             # Compare tools
├── ARCHITECTURE.md                # Technical design
├── GETTING_STARTED.md             # Original guide
├── COMPARISON.md                  # Philosophy
└── unclass/                       # Dereg system (forked)
```

---

**Last Updated:** 2025-10-27
**Status:** MVP Complete, Ready for Demo
**Next Action:** Test on real contracts

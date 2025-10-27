# Contract Bot - Frontend Guide

## Quick Start

### Option 1: Double-click the BAT file
```
📁 C:\Users\alex\contract.bot\launch_frontend.bat
```
Just double-click this file and it will:
1. Start the Streamlit web server
2. Open your browser to http://localhost:8501
3. Show the dereg analysis interface

### Option 2: Command Line
```bash
cd C:\Users\alex\contract.bot\unclass
poetry run python run_app.py
```

---

## What You'll See

The frontend is the **unclass dereg Streamlit application** which now includes contract analysis capabilities.

### Main Interface Features:

1. **Document Upload**
   - Upload PDF, TXT, or Markdown files
   - Preview document contents
   - Size limits and validation

2. **Model Selection**
   - Choose Claude 3.5, 3.7, or 4.0 Sonnet
   - See pricing and capabilities
   - Real-time cost estimates

3. **Analysis Options**
   - DODD deregulatory analysis (existing)
   - Contract efficiency analysis (new - needs UI integration)
   - Custom prompts and settings

4. **Results Display**
   - Formatted analysis results
   - Cost and token usage
   - Export to Markdown
   - Download reports

5. **Context Viewer**
   - View Executive Orders
   - SecDef memos
   - Reference documents

---

## Current State

### ✅ What's Working:
- **Backend:** Contract analysis module fully integrated
- **CLI:** Can run contract analysis from command line
- **Data:** 71-category LCAT database available
- **API:** All analysis functions ready

### 🔨 What Needs UI Work:
The Streamlit frontend was built for **DODD analysis**, not contracts yet.

To add contract analysis to the UI, you'd need to:
1. Edit `unclass/src/dereg/app/streamlit_app.py`
2. Add "Contract Analysis" tab/section
3. Wire up contract upload and analysis
4. Display DOGE scoring results

**For now, use the CLI interface:**
```bash
python contract_doge_scorer.py your_contract.pdf
```

---

## URL

Once launched, access at:
**http://localhost:8501**

---

## Demo Current Frontend

### What You Can Do Now:
1. Launch: `launch_frontend.bat`
2. Upload a DODD (DoD Directive) PDF
3. Select Claude model
4. View deregulatory analysis
5. Export results

### To Analyze Contracts:
**Use CLI for now:**
```bash
cd C:\Users\alex\contract.bot
python contract_doge_scorer.py test_contract.txt
```

---

## Adding Contract Analysis to Frontend

If you want to add contracts to the Streamlit UI:

### 1. Edit the Streamlit App
File: `unclass/src/dereg/app/streamlit_app.py`

Add a new tab/section:
```python
tab1, tab2 = st.tabs(["DODD Analysis", "Contract Analysis"])

with tab2:
    st.header("Contract Analysis")
    contract_file = st.file_uploader("Upload Contract", type=['pdf', 'txt'])

    if contract_file and st.button("Analyze Contract"):
        # Import contract analyzer
        from dereg.contract import ContractAnalyzer

        analyzer = ContractAnalyzer()
        result = analyzer.analyze_contract(contract_file)

        # Display results
        st.subheader(f"Efficiency Score: {result['efficiency_score']}/10")
        st.json(result)
```

### 2. Restart Frontend
```bash
# Stop with Ctrl+C
# Restart
poetry run python run_app.py
```

---

## Architecture

```
Frontend (Streamlit)
    ↓
src/dereg/app/streamlit_app.py
    ↓
src/dereg/contract/analyzer.py  (NEW - needs wiring)
    ↓
contract_doge_scorer.py logic
    ↓
Claude API
    ↓
Results displayed in browser
```

---

## Current Best Practice

**For production use right now:**

1. **Command Line Interface** (fully working):
   ```bash
   python contract_doge_scorer.py contract.pdf
   ```

2. **Batch Processing**:
   ```bash
   for f in contracts/*.pdf; do
       python contract_doge_scorer.py "$f"
   done
   ```

3. **Web Frontend** (for DODD analysis):
   ```bash
   launch_frontend.bat
   ```

---

## Summary

**The BAT file (`launch_frontend.bat`) will:**
- ✅ Launch the Streamlit web server
- ✅ Open http://localhost:8501
- ✅ Show the dereg analysis interface

**But for contract analysis specifically:**
- Use the CLI: `python contract_doge_scorer.py`
- Frontend shows DODD analysis (existing functionality)
- Adding contract UI tab is ~1 hour of work

---

## Files

- **Launch:** `launch_frontend.bat`
- **CLI Tool:** `contract_doge_scorer.py`
- **Frontend Code:** `unclass/src/dereg/app/streamlit_app.py`
- **This Guide:** `FRONTEND_GUIDE.md`

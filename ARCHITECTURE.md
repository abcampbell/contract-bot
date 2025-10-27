# System Architecture - DOGE Contract Analysis

## High-Level Overview

```
┌─────────────────────────────────────────────────────────────┐
│                    CONTRACT.BOT SYSTEM                       │
│                                                              │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐     │
│  │ DOGE Scorer  │  │  Compliance  │  │   Unclass    │     │
│  │  (Efficiency)│  │   Checker    │  │   (Direg)    │     │
│  │    NEW MVP   │  │  (Legal FAR) │  │  (Directives)│     │
│  └──────────────┘  └──────────────┘  └──────────────┘     │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

---

## DOGE Scorer Architecture (Main MVP)

```
┌─────────────────────────────────────────────────────────────┐
│                      USER INPUT                              │
│                  contract.pdf                                │
└───────────────────────┬─────────────────────────────────────┘
                        │
                        ▼
┌─────────────────────────────────────────────────────────────┐
│                  PDF EXTRACTION                              │
│              (pdfplumber library)                            │
│                                                              │
│  • Opens PDF file                                            │
│  • Extracts text page by page                               │
│  • Handles up to 100 pages                                   │
│  • Cleans and formats text                                   │
└───────────────────────┬─────────────────────────────────────┘
                        │
                        ▼
┌─────────────────────────────────────────────────────────────┐
│                TEXT PREPROCESSING                            │
│                                                              │
│  • Truncate if > 400K chars (~100K tokens)                   │
│  • Preserve structure and formatting                         │
│  • Add truncation notice if needed                           │
└───────────────────────┬─────────────────────────────────────┘
                        │
                        ▼
┌─────────────────────────────────────────────────────────────┐
│              PROMPT CONSTRUCTION                             │
│                                                              │
│  ┌─────────────────────────────────────────────┐            │
│  │  DOGE EVALUATION PROMPT (System)            │            │
│  │  ───────────────────────────────────────    │            │
│  │  • Focus areas defined                       │            │
│  │  • Scoring guidance provided                 │            │
│  │  • JSON output format specified              │            │
│  │  • Evidence requirements stated              │            │
│  └─────────────────────────────────────────────┘            │
│                      +                                       │
│  ┌─────────────────────────────────────────────┐            │
│  │  CONTRACT TEXT (User)                        │            │
│  │  ───────────────────────────────────────     │            │
│  │  • Full extracted text                       │            │
│  │  • Structured for analysis                   │            │
│  └─────────────────────────────────────────────┘            │
└───────────────────────┬─────────────────────────────────────┘
                        │
                        ▼
┌─────────────────────────────────────────────────────────────┐
│               CLAUDE API CALL                                │
│          (claude-sonnet-4-20250514)                          │
│                                                              │
│  Request:                                                    │
│  • Model: Claude Sonnet 4.0                                  │
│  • Max tokens: 8192                                          │
│  • Messages: [prompt + contract text]                        │
│                                                              │
│  Response:                                                   │
│  • Efficiency score (1-10)                                   │
│  • Findings by category                                      │
│  • Red flags                                                 │
│  • Recommendations                                           │
│  • Token usage metadata                                      │
└───────────────────────┬─────────────────────────────────────┘
                        │
                        ▼
┌─────────────────────────────────────────────────────────────┐
│              JSON PARSING & ERROR HANDLING                   │
│                                                              │
│  Try:                                                        │
│    └─> Parse JSON response                                   │
│         └─> Extract structured data                          │
│                                                              │
│  Catch:                                                      │
│    └─> JSON parse error                                      │
│         └─> Wrap raw response                                │
│         └─> Continue with fallback structure                 │
└───────────────────────┬─────────────────────────────────────┘
                        │
                        ▼
┌─────────────────────────────────────────────────────────────┐
│              OUTPUT FORMATTING                               │
│                                                              │
│  • Generate visual score bar (████░░░░░░)                    │
│  • Format red flags section                                  │
│  • Group findings by category:                               │
│    ├─ 💰 Fraud, Waste & Abuse                               │
│    ├─ 🏆 Competition Issues                                  │
│    ├─ 📋 Duplicative Work                                    │
│    └─ 📏 Best Practice Violations                            │
│  • Add positive aspects                                      │
│  • Format prioritized recommendations                        │
│  • Include cost metadata                                     │
└───────────────────────┬─────────────────────────────────────┘
                        │
                        ▼
┌─────────────────────────────────────────────────────────────┐
│                  OUTPUT DELIVERY                             │
│                                                              │
│  ┌─────────────────────┐    ┌─────────────────────┐        │
│  │   Console Output    │    │   File Output       │        │
│  │   (Real-time)       │    │   (.txt file)       │        │
│  │                     │    │                     │        │
│  │ • Formatted report  │    │ • Same content      │        │
│  │ • Color-coded       │    │ • Persistent        │        │
│  │ • Interactive       │    │ • Shareable         │        │
│  └─────────────────────┘    └─────────────────────┘        │
└─────────────────────────────────────────────────────────────┘
```

---

## Data Flow Diagram

```
PDF File
   │
   │ (pdfplumber.open)
   ▼
Raw Text (string)
   │
   │ (truncate if needed)
   ▼
Processed Text (~400K chars max)
   │
   │ (combine with prompt)
   ▼
API Request
   │
   │ (Claude API)
   ▼
JSON Response
{
  "efficiency_score": 4,
  "findings": {...},
  "red_flags": [...],
  "recommendations": [...]
}
   │
   │ (parse + format)
   ▼
Formatted Report
   │
   ├─> Console (print)
   └─> File (write)
```

---

## Component Dependencies

```
contract_doge_scorer.py
│
├── pdfplumber
│   └── PDF text extraction
│
├── anthropic
│   ├── Claude API client
│   └── Message creation/handling
│
├── python-dotenv
│   └── Environment variable loading
│
├── json
│   └── Response parsing
│
└── pathlib, os, sys
    └── File system operations
```

---

## Prompt Architecture

```
┌─────────────────────────────────────────────────────────────┐
│              DOGE EVALUATION PROMPT                          │
│                                                              │
│  1. ROLE DEFINITION                                          │
│     └─> "You are a DOGE auditor..."                          │
│                                                              │
│  2. ANALYSIS CATEGORIES                                      │
│     ├─> Fraud, Waste & Abuse Indicators                      │
│     ├─> Competition & Sole Source Issues                     │
│     ├─> Duplicative Work                                     │
│     └─> Best Practice Violations                             │
│                                                              │
│  3. OUTPUT FORMAT SPECIFICATION                              │
│     └─> JSON schema with required fields                     │
│                                                              │
│  4. SCORING GUIDANCE                                         │
│     ├─> 9-10: Exemplary                                      │
│     ├─> 7-8: Good                                            │
│     ├─> 5-6: Adequate                                        │
│     ├─> 3-4: Poor                                            │
│     └─> 1-2: Critical                                        │
│                                                              │
│  5. QUALITY INSTRUCTIONS                                     │
│     ├─> Be thorough but fair                                 │
│     ├─> Only flag real issues                                │
│     ├─> Cite evidence                                        │
│     └─> Acknowledge positive aspects                         │
└─────────────────────────────────────────────────────────────┘
```

---

## Comparison: Three Tools Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    DOGE SCORER (NEW)                         │
│                                                              │
│  Input: Contract PDF                                         │
│  Process: DOGE evaluation prompt                             │
│  Output: 1-10 score + categorized findings                   │
│  Model: Claude Sonnet 4.0                                    │
│  Cost: ~$0.05                                                │
└─────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────┐
│                COMPLIANCE CHECKER (ORIGINAL)                 │
│                                                              │
│  Input: Contract PDF                                         │
│  Process: FAR compliance prompt                              │
│  Output: List of compliance issues                           │
│  Model: Claude Sonnet 4.0                                    │
│  Cost: ~$0.03                                                │
└─────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────┐
│                    UNCLASS DEREG                             │
│                                                              │
│  Input: DoD Directive PDFs (bulk)                            │
│  Process: Deregulatory analysis                              │
│  Output: CSV + Markdown + Web UI                             │
│  Models: Claude 3.5/3.7/4.0 (multi-model)                    │
│  Cost: ~$0.10-0.30                                           │
└─────────────────────────────────────────────────────────────┘
```

---

## Future Integration Architecture

```
┌─────────────────────────────────────────────────────────────┐
│              UNIFIED CONTRACT ANALYSIS SYSTEM                │
│                                                              │
│  ┌──────────────────────────────────────────────┐           │
│  │         WEB INTERFACE (Streamlit)            │           │
│  │  ┌────────┐  ┌────────┐  ┌────────┐         │           │
│  │  │Upload  │  │Analyze │  │Export  │         │           │
│  │  │Contract│  │  PDF   │  │Results │         │           │
│  │  └────────┘  └────────┘  └────────┘         │           │
│  └──────────────┬───────────────────────────────┘           │
│                 │                                            │
│                 ▼                                            │
│  ┌──────────────────────────────────────────────┐           │
│  │         ANALYSIS ORCHESTRATOR                 │           │
│  │  ┌────────────┐  ┌─────────────┐             │           │
│  │  │   Route    │  │   Combine   │             │           │
│  │  │  Analysis  │  │   Results   │             │           │
│  │  └────────────┘  └─────────────┘             │           │
│  └──┬────────────┬────────────┬──────────────────┘           │
│     │            │            │                              │
│     ▼            ▼            ▼                              │
│  ┌─────┐    ┌─────┐      ┌─────┐                           │
│  │DOGE │    │FAR  │      │Other│                           │
│  │Score│    │Check│      │Tools│                           │
│  └─────┘    └─────┘      └─────┘                           │
│     │            │            │                              │
│     └────────────┴────────────┘                              │
│                  │                                           │
│                  ▼                                           │
│  ┌──────────────────────────────────────────────┐           │
│  │         DATABASE / STORAGE                    │           │
│  │  • Contract metadata                          │           │
│  │  • Analysis results                           │           │
│  │  • Historical scores                          │           │
│  │  • Trend data                                 │           │
│  └──────────────────────────────────────────────┘           │
│                  │                                           │
│                  ▼                                           │
│  ┌──────────────────────────────────────────────┐           │
│  │         REPORTING / DASHBOARDS                │           │
│  │  • Score trends                               │           │
│  │  • Portfolio analysis                         │           │
│  │  • Comparative benchmarks                     │           │
│  └──────────────────────────────────────────────┘           │
└─────────────────────────────────────────────────────────────┘
```

**Note:** This is a future vision. Current MVP is the single-script DOGE Scorer.

---

## Error Handling Flow

```
PDF Input
   │
   ├─> File Not Found ──────────> ERROR: Exit with message
   │
   ├─> PDF Extraction Fails ────> ERROR: Exit with message
   │
   ▼
Text Extracted
   │
   ├─> Too Long (>400K) ────────> TRUNCATE: Add notice
   │
   ▼
API Call
   │
   ├─> API Key Missing ──────────> ERROR: Exit with message
   │
   ├─> API Error ────────────────> ERROR: Return error dict
   │
   ├─> Timeout ──────────────────> ERROR: Return error dict
   │
   ▼
Response Received
   │
   ├─> JSON Parse Error ─────────> FALLBACK: Wrap raw response
   │
   ├─> Missing Fields ───────────> FALLBACK: Use defaults
   │
   ▼
Success
   │
   └─> Format and Output
```

---

## Token Budget Management

```
Contract Text
   │
   ├─> Length Check
   │
   ├─> < 100K tokens ──────> Use as-is
   │
   ├─> 100K-200K tokens ───> TRUNCATE to 100K
   │                          Add truncation notice
   │
   └─> > 200K tokens ───────> TRUNCATE to 100K
                              Strong truncation notice

Prompt Template: ~2K tokens
Contract Text: ~100K tokens max
Max Output: 8K tokens
Total: ~110K tokens/request

Cost Calculation:
Input: (2K + 100K) × $0.000003 = $0.306
Output: 8K × $0.000015 = $0.120
Total: ~$0.43 per maximum-length contract

Typical contract (20-30 pages):
Input: ~20K tokens × $0.000003 = $0.060
Output: 3K tokens × $0.000015 = $0.045
Total: ~$0.10 per typical contract
```

---

## File System Layout

```
contract.bot/
│
├── Scripts
│   ├── contract_doge_scorer.py    # Main MVP (NEW)
│   ├── contract_check.py          # Compliance checker
│   └── test_setup.py              # Setup verification
│
├── Documentation
│   ├── SUMMARY.md                 # Project overview
│   ├── DOGE_SCORER_README.md     # Usage guide
│   ├── QUICK_REFERENCE.md        # Cheat sheet
│   ├── TOOL_COMPARISON.md        # Tool comparison
│   ├── ARCHITECTURE.md           # This file
│   ├── GETTING_STARTED.md        # Original guide
│   └── COMPARISON.md             # Philosophy
│
├── Configuration
│   └── .env                       # API keys (gitignored)
│
├── Output (generated)
│   └── *_doge_evaluation.txt     # Analysis results
│
└── External
    └── unclass/                   # Forked dereg repo
```

---

## Technology Stack

```
┌─────────────────────────────────────────────────────────────┐
│                    TECHNOLOGY LAYERS                         │
│                                                              │
│  ┌──────────────────────────────────────────┐               │
│  │         Application Layer                 │               │
│  │  • Python 3.9+                            │               │
│  │  • Single script architecture             │               │
│  │  • CLI interface                          │               │
│  └──────────────────────────────────────────┘               │
│                       │                                      │
│  ┌──────────────────────────────────────────┐               │
│  │         Library Layer                     │               │
│  │  • pdfplumber: PDF extraction             │               │
│  │  • anthropic: Claude API client           │               │
│  │  • python-dotenv: Config management       │               │
│  │  • json: Response parsing                 │               │
│  └──────────────────────────────────────────┘               │
│                       │                                      │
│  ┌──────────────────────────────────────────┐               │
│  │         AI Model Layer                    │               │
│  │  • Claude Sonnet 4.0                      │               │
│  │  • Model: claude-sonnet-4-20250514        │               │
│  │  • Context: 200K tokens                   │               │
│  │  • Output: 8K tokens max                  │               │
│  └──────────────────────────────────────────┘               │
│                       │                                      │
│  ┌──────────────────────────────────────────┐               │
│  │         Infrastructure Layer              │               │
│  │  • Anthropic API (HTTPS)                  │               │
│  │  • Local file system                      │               │
│  │  • Environment variables                  │               │
│  └──────────────────────────────────────────┘               │
└─────────────────────────────────────────────────────────────┘
```

---

## Security Considerations

```
┌─────────────────────────────────────────────────────────────┐
│                    SECURITY MODEL                            │
│                                                              │
│  API Key Protection:                                         │
│  ├─> Stored in .env file (not in code)                       │
│  ├─> .env is gitignored                                      │
│  └─> Loaded via python-dotenv                                │
│                                                              │
│  Data Handling:                                              │
│  ├─> Only unclassified contracts                             │
│  ├─> No data stored by Anthropic (per TOS)                   │
│  ├─> Local processing and storage                            │
│  └─> Output files stored locally                             │
│                                                              │
│  Input Validation:                                           │
│  ├─> File existence check                                    │
│  ├─> PDF format validation                                   │
│  └─> Text length limits                                      │
│                                                              │
│  Error Handling:                                             │
│  ├─> Graceful failures                                       │
│  ├─> No sensitive data in error messages                     │
│  └─> Logging without API keys                                │
└─────────────────────────────────────────────────────────────┘
```

---

## Performance Characteristics

```
┌─────────────────────────────────────────────────────────────┐
│                  PERFORMANCE METRICS                         │
│                                                              │
│  Latency:                                                    │
│  ├─> PDF extraction: 1-5 seconds                             │
│  ├─> API call: 20-50 seconds                                 │
│  └─> Output formatting: <1 second                            │
│  Total: 30-60 seconds per contract                           │
│                                                              │
│  Throughput:                                                 │
│  ├─> Sequential: 1-2 contracts/minute                        │
│  └─> Parallel: Limited by API rate limits                    │
│                                                              │
│  Scalability:                                                │
│  ├─> Handles contracts up to 100 pages                       │
│  ├─> Automatic truncation for longer documents               │
│  └─> Memory efficient (streams PDF pages)                    │
│                                                              │
│  Cost Efficiency:                                            │
│  ├─> ~$0.05 per typical contract                             │
│  ├─> ~$0.10 per long contract                                │
│  └─> Scales linearly with volume                             │
└─────────────────────────────────────────────────────────────┘
```

---

## MVP vs Future State

```
┌─────────────────────────────────────────────────────────────┐
│                    CURRENT MVP                               │
│                                                              │
│  • Single Python script                                      │
│  • Command-line interface                                    │
│  • One contract at a time                                    │
│  • Console + file output                                     │
│  • Manual execution                                          │
│  • No database                                               │
│  • No web interface                                          │
│                                                              │
│  Strengths:                                                  │
│  ✓ Simple to understand                                      │
│  ✓ Easy to demo                                              │
│  ✓ Fast to modify                                            │
│  ✓ No infrastructure needed                                  │
└─────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────┐
│                   FUTURE STATE (IF VALIDATED)                │
│                                                              │
│  • Modular Python package                                    │
│  • Web + CLI interfaces                                      │
│  • Batch processing                                          │
│  • Database storage                                          │
│  • API endpoints                                             │
│  • Dashboard/reporting                                       │
│  • Historical tracking                                       │
│  • Integration with contract systems                         │
│                                                              │
│  Build only if:                                              │
│  ✓ COs actively use MVP                                      │
│  ✓ Clear ROI demonstrated                                    │
│  ✓ Budget approved                                           │
│  ✓ Requirements validated                                    │
└─────────────────────────────────────────────────────────────┘
```

---

This architecture supports the **Minimum Viable Product** philosophy:
- Simple enough to demo in 5 minutes
- Powerful enough to provide real value
- Flexible enough to evolve based on feedback
- Cheap enough to fail fast if needed

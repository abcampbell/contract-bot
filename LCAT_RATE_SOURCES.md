# Labor Category (LCAT) Rate Benchmarks - Data Sources

## ⚠️ IMPORTANT: Data Source Validation Needed

The rates in `INTEGRATION_PLAN.md` are **illustrative examples only**. Before building the validator, we need to source **actual government rate data**.

---

## Official Government Data Sources

### 1. **GSA OASIS+ (Best Primary Source)**

**URL:** https://www.gsa.gov/buy-through-us/products-and-services/professional-services/oasis-plus

**What it is:**
- Government-wide contract vehicle for professional services
- Contains approved labor categories and ceiling rates
- Updated regularly, authoritative for federal contracts

**How to get rates:**
1. Visit OASIS+ portal
2. Download "Labor Category Descriptions and Rates"
3. Filter by domain (IT, Engineering, etc.)
4. Extract ceiling rates by LCAT

**Status:** ❌ Need to manually download and extract
**Priority:** 🔥 HIGH - Most authoritative source

---

### 2. **GSA Multiple Award Schedule (MAS) / Professional Services Schedule (PSS)**

**URL:** https://www.gsaelibrary.gsa.gov/

**What it is:**
- eLibrary contains awarded GSA Schedule contracts
- Can search by labor category
- Shows rates from multiple vendors

**How to get rates:**
1. Go to GSA eLibrary
2. Search for "Special Item Number" (SIN) related to your service
   - SIN 54151S: Information Technology Professional Services
   - SIN 874: Mission Oriented Business Integrated Services
3. Filter by labor category (e.g., "Data Scientist")
4. View rates from multiple vendors
5. Calculate median, min, max across vendors

**Example Search:**
```
SIN: 54151S
Labor Category: Data Scientist
Results: 50+ vendors with rates ranging $85-165/hour
Median: ~$110/hour
```

**Status:** ❌ Need to scrape or manually collect
**Priority:** 🔥 HIGH - Real market rates

---

### 3. **SAM.gov Contract Awards (Historical Data)**

**URL:** https://sam.gov/search/?index=awards

**What it is:**
- Federal contract award database
- Shows actual awarded contracts with pricing
- Can filter by NAICS code, agency, date

**How to get rates:**
1. Search for recent contracts (last 2 years)
2. Filter by keywords: "data science", "software development", "AI"
3. Download contract awards
4. Extract pricing information from contract documents
5. Calculate historical averages

**Limitations:**
- Not all contracts show labor rates publicly
- Need to parse PDF contract documents
- Time-consuming but most accurate

**Status:** ❌ Requires web scraping or API access
**Priority:** 🔶 MEDIUM - Most accurate but time-intensive

---

### 4. **DCAA/DCMA Rate Guides (DoD Specific)**

**What it is:**
- Defense Contract Audit Agency publishes rate guidance
- Defense Contract Management Agency has pricing references
- Industry-specific benchmarks

**Where to find:**
- DCAA Information for Contractors: https://www.dcaa.mil/Home/Guidance-for-Contractors/
- Often distributed internally to contracting officers
- May not be publicly available

**Status:** ❌ Need to request from DoD contracting office
**Priority:** 🔶 MEDIUM - DoD specific, may require CAC access

---

### 5. **Bureau of Labor Statistics (BLS)**

**URL:** https://www.bls.gov/oes/

**What it is:**
- Occupational Employment and Wage Statistics
- Official government salary data
- Updated annually

**How to use:**
1. Find SOC (Standard Occupational Classification) code
2. Look up median wage
3. **Convert to contractor rate:** Multiply by 1.5-2.0x
   - Accounts for overhead, G&A, profit, benefits

**Example:**
```
SOC 15-1252: Software Developers
Median Wage: $55/hour (employee)
Contractor Rate: $82-110/hour (1.5-2.0x multiplier)
```

**Status:** ✅ Publicly available, easy to access
**Priority:** 🔶 MEDIUM - Need to convert employee to contractor rates

---

## Labor Category Taxonomy

### Standard Government Labor Categories

Here are the **official LCAT names** used in government contracts (need actual rates from sources above):

#### **Information Technology**
```
Junior Level (0-3 years):
├─ Software Developer I
├─ Web Developer I
├─ Database Administrator I
├─ Network Engineer I
└─ IT Support Specialist I

Mid Level (3-7 years):
├─ Software Developer II
├─ Senior Software Developer
├─ Systems Architect
├─ Database Administrator II
└─ Network Engineer II

Senior Level (7+ years):
├─ Software Developer III
├─ Lead Software Engineer
├─ Enterprise Architect
├─ Principal Systems Engineer
└─ IT Program Manager
```

#### **Data Science / AI**
```
Junior Level:
├─ Data Analyst I
├─ Junior Data Scientist
└─ Analytics Associate

Mid Level:
├─ Data Scientist II
├─ Data Engineer
├─ Machine Learning Engineer
├─ AI/ML Specialist
└─ Analytics Manager

Senior Level:
├─ Senior Data Scientist
├─ Principal Data Scientist
├─ Chief Data Scientist
└─ AI Research Scientist
```

#### **Business / Management**
```
Analyst Level:
├─ Business Analyst I
├─ Business Analyst II
├─ Senior Business Analyst
└─ Lead Business Analyst

Consultant Level:
├─ Management Consultant
├─ Strategy Consultant
├─ Senior Consultant
└─ Principal Consultant

Leadership:
├─ Program Manager I/II/III
├─ Project Manager I/II/III
├─ Strategic Advisor
└─ Executive Consultant
```

#### **Administrative / Support**
```
├─ Administrative Assistant
├─ Executive Assistant
├─ Program Coordinator
├─ Contracts Administrator
└─ Financial Analyst
```

---

## Rate Ranges by Source (Examples - Need Verification)

### IT / Software Development

| LCAT | BLS Base | GSA Range (Est.) | Your Contract | Notes |
|------|----------|------------------|---------------|-------|
| Software Developer I | $45-55 | $60-95 | - | Entry level |
| Software Developer II | $55-70 | $75-115 | - | Mid level |
| Software Developer III | $70-85 | $95-140 | - | Senior level |
| Senior Software Engineer | $80-100 | $105-155 | - | Lead/architect |

### Data Science / AI

| LCAT | BLS Base | GSA Range (Est.) | Your Contract | Notes |
|------|----------|------------------|---------------|-------|
| Data Scientist I | $60-75 | $80-125 | - | Entry level |
| Data Scientist II | $75-95 | $100-145 | **$125** | Mid level - **YOUR CONTRACT** |
| Data Scientist III | $90-110 | $120-175 | - | Senior level |
| AI/ML Engineer | $85-105 | $115-165 | - | Specialized |

**Your Catapult Contract: $125/hour**
- Maps to: Data Scientist II / AI Engineer
- Estimated GSA Max: $145/hour (within ceiling)
- Estimated GSA Median: $100-110/hour (25% above median)

### Business / Management

| LCAT | BLS Base | GSA Range (Est.) | Your Contract | Notes |
|------|----------|------------------|---------------|-------|
| Business Analyst I | $50-60 | $70-100 | - | Entry level |
| Business Analyst II | $60-75 | $85-120 | - | Mid level |
| Management Consultant | $90-120 | $125-185 | - | Senior consultant |
| Strategic Advisor | $100-140 | $140-200 | - | Executive level |

---

## How to Build Real Rate Database

### **Step 1: Collect GSA OASIS+ Rates**

```bash
# Manual steps:
1. Go to: https://www.gsa.gov/buy-through-us/products-and-services/professional-services/oasis-plus
2. Navigate to "Labor Categories and Rates"
3. Download Excel/CSV file
4. Filter by domain: "IT Services", "Data Analytics", etc.
5. Extract: LCAT name, min rate, median rate, max rate
```

### **Step 2: Scrape GSA eLibrary**

```python
# Automated scraping (if API available)
import requests
from bs4 import BeautifulSoup

def scrape_gsa_elibrary(sin_code: str, lcat_keyword: str):
    """
    Scrape GSA eLibrary for labor category rates.

    Note: This is illustrative - need to check GSA's terms of service
    and use their API if available.
    """
    url = f"https://www.gsaelibrary.gsa.gov/ElibMain/search?q={lcat_keyword}&sin={sin_code}"

    # Would need to:
    # 1. Parse search results
    # 2. Extract vendor rates
    # 3. Calculate statistics

    return {
        "lcat": lcat_keyword,
        "vendor_count": 50,
        "rates": [85, 95, 105, 110, 120, 125, 135, 145],
        "median": 110,
        "min": 85,
        "max": 145
    }
```

### **Step 3: Query SAM.gov API**

```python
# SAM.gov has an API for contract data
# Requires registration: https://open.gsa.gov/api/sam-api/

import requests

def get_sam_contracts(naics_code: str, keywords: list):
    """
    Query SAM.gov contract awards.

    API Documentation: https://open.gsa.gov/api/sam-api/
    """
    api_key = "YOUR_SAM_API_KEY"
    url = "https://api.sam.gov/prod/opportunities/v2/search"

    params = {
        "api_key": api_key,
        "naics": naics_code,
        "keywords": ",".join(keywords),
        "limit": 100
    }

    response = requests.get(url, params=params)
    return response.json()
```

---

## Recommended Approach

### **Phase 1: Quick Start (This Week)**

Use **BLS + Manual GSA Spot Checks**:
1. Get BLS rates for relevant SOC codes
2. Multiply by 1.5-2.0x for contractor rates
3. Manually check 5-10 GSA contracts to validate
4. Use this as "good enough" benchmark

**Effort:** 2-3 hours
**Accuracy:** 70-80%
**Good for:** Initial validation, proof of concept

### **Phase 2: GSA eLibrary Data (Week 2)**

Collect GSA MAS/PSS rates:
1. Search eLibrary for 20-30 key LCATs
2. Record rates from 5-10 vendors per LCAT
3. Calculate median/min/max
4. Build rate table

**Effort:** 1-2 days
**Accuracy:** 85-90%
**Good for:** Production use, defensible benchmarks

### **Phase 3: Full Database (Month 2)**

Build comprehensive database:
1. GSA OASIS+ rates (if downloadable)
2. SAM.gov historical data via API
3. Regular updates (quarterly)
4. Advanced analytics (trends, regional variations)

**Effort:** 1-2 weeks
**Accuracy:** 95%+
**Good for:** Enterprise deployment, trend analysis

---

## Where the Placeholder Rates Came From

The rates in `INTEGRATION_PLAN.md` were:
1. ❌ **Not from official sources** (yet)
2. ✅ Based on my knowledge of typical government contractor rates
3. ✅ Roughly aligned with industry norms
4. ⚠️ **Should be replaced** with actual GSA/BLS data

**Bottom line:** They're reasonable estimates, but you're right to want official sources before using them in production.

---

## Action Items for You

### **Option A: Manual Quick Start** (Recommended)
1. Visit GSA eLibrary: https://www.gsaelibrary.gsa.gov/
2. Search for "Data Scientist" under SIN 54151S
3. Record 10-15 vendor rates
4. I'll build the validator with YOUR collected data

### **Option B: BLS-Based Approach**
1. I pull BLS data for relevant SOC codes
2. Apply 1.5-2.0x contractor multiplier
3. Use as baseline, refine over time

### **Option C: Wait for Official Data**
1. Request GSA OASIS+ rate sheets from your contracting office
2. Once received, I build validator with official data
3. Most accurate, but requires internal access

---

## Summary

**What you asked for:** Real LCAT rate breakdowns to inspect

**What I have now:**
- ❌ Official GSA rates (need to download)
- ✅ BLS salary data (publicly available)
- ✅ Industry knowledge of typical ranges
- ✅ Data source URLs and collection methods

**What we need:**
- 2-3 hours to collect real GSA eLibrary rates
- OR access to OASIS+ rate sheets from your CO
- OR use BLS as starting point with ~80% accuracy

**My recommendation:** Let me pull BLS data now as a starting point, then you can refine with GSA data when you have time.

---

Want me to:
1. Pull BLS data for relevant SOC codes and build a baseline rate table?
2. Wait while you collect GSA rates manually?
3. Build validator with placeholder rates but clearly mark them as "pending validation"?

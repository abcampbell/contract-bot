#!/usr/bin/env python3
"""
Create comprehensive LCAT database with expanded categories
Based on BLS May 2024 data (expanded from our 16 core categories)
"""

import csv
import json

# Expanded BLS wage data (May 2024) - comprehensive set for government contracting
BLS_COMPREHENSIVE_DATA = {
    # Software Development & Engineering
    "15-1252": ("Software Developers", 63.59),
    "15-1256": ("Software Quality Assurance Analysts", 48.29),
    "15-1255": ("Web Developers", 40.01),
    "15-1299": ("Computer Occupations, All Other", 47.68),
    "15-1244": ("Network and Computer Systems Administrators", 44.89),
    "15-1257": ("Web and Digital Interface Designers", 40.01),

    # Data Science & Analytics
    "15-2051": ("Data Scientists", 54.13),
    "15-2041": ("Statisticians", 49.08),
    "15-1211": ("Computer Systems Analysts", 50.34),
    "15-1221": ("Computer and Information Research Scientists", 73.03),
    "15-2099": ("Mathematical Science Occupations, All Other", 45.62),

    # Cybersecurity & Information Security
    "15-1212": ("Information Security Analysts", 57.59),
    "15-1299-01": ("Information Security Engineers", 62.00),  # Specialized

    # Database & Systems
    "15-1242": ("Database Administrators", 48.34),
    "15-1243": ("Database Architects", 56.90),
    "15-1241": ("Computer Network Architects", 59.68),

    # Business & Management Analysts
    "13-1111": ("Management Analysts", 48.09),
    "13-1161": ("Market Research Analysts", 35.81),
    "13-1199": ("Business Operations Specialists, All Other", 39.45),
    "13-2011": ("Accountants and Auditors", 40.99),
    "13-2051": ("Financial Analysts", 48.77),

    # Project & Program Management
    "11-3021": ("Computer and Information Systems Managers", 81.29),
    "11-9199": ("Managers, All Other", 57.69),
    "11-3051": ("Industrial Production Managers", 56.48),
    "11-9041": ("Architectural and Engineering Managers", 78.85),

    # Technical Support
    "15-1232": ("Computer User Support Specialists", 28.16),
    "15-1231": ("Computer Network Support Specialists", 32.77),
    "17-3025": ("Environmental Engineering Technologists", 28.97),

    # Administrative & Clerical
    "43-6014": ("Secretaries and Administrative Assistants", 21.27),
    "43-6011": ("Executive Secretaries and Executive Administrative Assistants", 32.19),
    "43-1011": ("First-Line Supervisors of Office Support Workers", 31.02),
    "43-3031": ("Bookkeeping, Accounting, and Auditing Clerks", 23.37),

    # Engineering (for DoD contracts)
    "17-2141": ("Mechanical Engineers", 48.86),
    "17-2071": ("Electrical Engineers", 53.47),
    "17-2112": ("Industrial Engineers", 49.98),
    "17-2051": ("Civil Engineers", 45.43),
    "17-2061": ("Computer Hardware Engineers", 63.76),
    "17-2199": ("Engineers, All Other", 52.95),

    # Specialized IT Roles
    "15-1245": ("Database Administrators and Architects", 51.43),
    "15-1251": ("Computer Programmers", 50.15),
    "15-1299-08": ("Cloud Architects", 72.00),  # Estimated specialized
    "15-1299-09": ("DevOps Engineers", 65.00),  # Estimated specialized

    # Research & Development
    "19-1029": ("Biological Scientists, All Other", 44.27),
    "19-2012": ("Physicists", 68.63),
    "19-4061": ("Social Science Research Assistants", 26.30),
}

# Comprehensive LCAT mappings
COMPREHENSIVE_LCAT_MAPPING = {
    # Software Development - Entry to Senior
    "Software Developer I": {"soc": "15-1252", "exp": "0-3 years", "mult": "low"},
    "Software Developer II": {"soc": "15-1252", "exp": "3-7 years", "mult": "median"},
    "Software Developer III": {"soc": "15-1252", "exp": "7+ years", "mult": "high"},
    "Senior Software Engineer": {"soc": "15-1252", "exp": "10+ years", "mult": "high"},
    "Lead Software Engineer": {"soc": "15-1252", "exp": "12+ years", "mult": "high"},

    # Specialized Development
    "Web Developer I": {"soc": "15-1255", "exp": "0-3 years", "mult": "low"},
    "Web Developer II": {"soc": "15-1255", "exp": "3-7 years", "mult": "median"},
    "Senior Web Developer": {"soc": "15-1255", "exp": "7+ years", "mult": "high"},

    # Quality Assurance
    "QA Analyst I": {"soc": "15-1256", "exp": "0-3 years", "mult": "low"},
    "QA Analyst II": {"soc": "15-1256", "exp": "3-7 years", "mult": "median"},
    "Senior QA Engineer": {"soc": "15-1256", "exp": "7+ years", "mult": "high"},

    # Data Science & Analytics
    "Data Analyst I": {"soc": "15-2051", "exp": "0-3 years", "mult": "low"},
    "Data Scientist I": {"soc": "15-2051", "exp": "0-3 years", "mult": "median"},
    "Data Scientist II": {"soc": "15-2051", "exp": "3-7 years", "mult": "high"},
    "Data Scientist III": {"soc": "15-2051", "exp": "7+ years", "mult": "high"},
    "Senior Data Scientist": {"soc": "15-2051", "exp": "10+ years", "mult": "high"},
    "Principal Data Scientist": {"soc": "15-1221", "exp": "12+ years", "mult": "high"},

    # AI/ML Specialized
    "AI/ML Engineer I": {"soc": "15-1221", "exp": "3-7 years", "mult": "median"},
    "AI/ML Engineer II": {"soc": "15-1221", "exp": "7+ years", "mult": "high"},
    "Senior AI/ML Engineer": {"soc": "15-1221", "exp": "10+ years", "mult": "high"},

    # Cybersecurity
    "Information Security Analyst I": {"soc": "15-1212", "exp": "0-3 years", "mult": "median"},
    "Information Security Analyst II": {"soc": "15-1212", "exp": "3-7 years", "mult": "high"},
    "Senior Security Engineer": {"soc": "15-1299-01", "exp": "7+ years", "mult": "high"},
    "Lead Security Architect": {"soc": "15-1299-01", "exp": "10+ years", "mult": "high"},

    # Database & Systems
    "Database Administrator I": {"soc": "15-1242", "exp": "0-3 years", "mult": "low"},
    "Database Administrator II": {"soc": "15-1242", "exp": "3-7 years", "mult": "median"},
    "Senior Database Administrator": {"soc": "15-1242", "exp": "7+ years", "mult": "high"},
    "Database Architect": {"soc": "15-1243", "exp": "7+ years", "mult": "high"},

    # Systems & Network
    "Systems Administrator I": {"soc": "15-1244", "exp": "0-3 years", "mult": "low"},
    "Systems Administrator II": {"soc": "15-1244", "exp": "3-7 years", "mult": "median"},
    "Senior Systems Administrator": {"soc": "15-1244", "exp": "7+ years", "mult": "high"},
    "Network Architect": {"soc": "15-1241", "exp": "7+ years", "mult": "high"},

    # Cloud & DevOps
    "Cloud Engineer I": {"soc": "15-1299-08", "exp": "3-7 years", "mult": "median"},
    "Cloud Engineer II": {"soc": "15-1299-08", "exp": "7+ years", "mult": "high"},
    "Cloud Architect": {"soc": "15-1299-08", "exp": "10+ years", "mult": "high"},
    "DevOps Engineer I": {"soc": "15-1299-09", "exp": "3-7 years", "mult": "median"},
    "DevOps Engineer II": {"soc": "15-1299-09", "exp": "7+ years", "mult": "high"},
    "Senior DevOps Engineer": {"soc": "15-1299-09", "exp": "10+ years", "mult": "high"},

    # Business Analysis
    "Business Analyst I": {"soc": "15-1211", "exp": "0-3 years", "mult": "low"},
    "Business Analyst II": {"soc": "15-1211", "exp": "3-7 years", "mult": "median"},
    "Senior Business Analyst": {"soc": "15-1211", "exp": "7+ years", "mult": "high"},
    "Lead Business Analyst": {"soc": "15-1211", "exp": "10+ years", "mult": "high"},

    # Management Consulting
    "Management Consultant": {"soc": "13-1111", "exp": "5+ years", "mult": "high"},
    "Senior Management Consultant": {"soc": "13-1111", "exp": "10+ years", "mult": "high"},
    "Principal Consultant": {"soc": "13-1111", "exp": "15+ years", "mult": "high"},
    "Strategic Advisor": {"soc": "13-1111", "exp": "12+ years", "mult": "high"},

    # Financial Analysis
    "Financial Analyst I": {"soc": "13-2051", "exp": "0-3 years", "mult": "low"},
    "Financial Analyst II": {"soc": "13-2051", "exp": "3-7 years", "mult": "median"},
    "Senior Financial Analyst": {"soc": "13-2051", "exp": "7+ years", "mult": "high"},

    # Program/Project Management
    "Project Manager I": {"soc": "11-3021", "exp": "3-7 years", "mult": "median"},
    "Project Manager II": {"soc": "11-3021", "exp": "7+ years", "mult": "high"},
    "Senior Project Manager": {"soc": "11-3021", "exp": "10+ years", "mult": "high"},
    "Program Manager I": {"soc": "11-3021", "exp": "7+ years", "mult": "high"},
    "Program Manager II": {"soc": "11-3021", "exp": "10+ years", "mult": "high"},
    "Senior Program Manager": {"soc": "11-3021", "exp": "12+ years", "mult": "high"},

    # Engineering (DoD common)
    "Mechanical Engineer I": {"soc": "17-2141", "exp": "0-3 years", "mult": "low"},
    "Mechanical Engineer II": {"soc": "17-2141", "exp": "3-7 years", "mult": "median"},
    "Senior Mechanical Engineer": {"soc": "17-2141", "exp": "7+ years", "mult": "high"},
    "Electrical Engineer I": {"soc": "17-2071", "exp": "0-3 years", "mult": "low"},
    "Electrical Engineer II": {"soc": "17-2071", "exp": "3-7 years", "mult": "median"},
    "Senior Electrical Engineer": {"soc": "17-2071", "exp": "7+ years", "mult": "high"},
    "Systems Engineer I": {"soc": "17-2199", "exp": "0-3 years", "mult": "low"},
    "Systems Engineer II": {"soc": "17-2199", "exp": "3-7 years", "mult": "median"},
    "Senior Systems Engineer": {"soc": "17-2199", "exp": "7+ years", "mult": "high"},

    # Technical Support
    "Help Desk Technician": {"soc": "15-1232", "exp": "0-2 years", "mult": "low"},
    "Technical Support Specialist I": {"soc": "15-1232", "exp": "2-5 years", "mult": "low"},
    "Technical Support Specialist II": {"soc": "15-1231", "exp": "5+ years", "mult": "median"},

    # Administrative
    "Administrative Assistant": {"soc": "43-6014", "exp": "Any", "mult": "low"},
    "Executive Assistant": {"soc": "43-6011", "exp": "5+ years", "mult": "median"},
    "Administrative Support Specialist": {"soc": "43-6014", "exp": "3+ years", "mult": "low"},
    "Office Manager": {"soc": "43-1011", "exp": "5+ years", "mult": "median"},
}

MULTIPLIERS = {"low": 1.5, "median": 1.75, "high": 2.0}

def build_database():
    """Build comprehensive LCAT database."""
    database = []

    for lcat_name, mapping in COMPREHENSIVE_LCAT_MAPPING.items():
        soc_code = mapping["soc"]

        if soc_code not in BLS_COMPREHENSIVE_DATA:
            continue

        occupation, employee_wage = BLS_COMPREHENSIVE_DATA[soc_code]
        multiplier_type = mapping["mult"]
        multiplier = MULTIPLIERS[multiplier_type]

        # Calculate rates
        base_rate = employee_wage * multiplier
        min_rate = round(base_rate * 0.85, 2)
        median_rate = round(base_rate, 2)
        max_rate = round(base_rate * 1.15, 2)

        database.append({
            "labor_category": lcat_name,
            "experience_level": mapping["exp"],
            "soc_code": soc_code,
            "bls_occupation": occupation,
            "bls_employee_wage": employee_wage,
            "contractor_multiplier": multiplier,
            "min_rate": min_rate,
            "median_rate": median_rate,
            "max_rate": max_rate,
            "data_source": "BLS May 2024",
            "notes": f"{multiplier_type} multiplier"
        })

    return database

def save_files(database):
    """Save to CSV and JSON."""
    # CSV
    with open("lcat_comprehensive_database.csv", 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=database[0].keys())
        writer.writeheader()
        writer.writerows(database)

    # JSON
    with open("lcat_comprehensive_database.json", 'w', encoding='utf-8') as f:
        json.dump(database, f, indent=2)

    print(f"Created comprehensive database with {len(database)} labor categories")
    print("Files: lcat_comprehensive_database.csv, lcat_comprehensive_database.json")

if __name__ == "__main__":
    db = build_database()
    save_files(db)

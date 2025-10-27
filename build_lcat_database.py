#!/usr/bin/env python3
"""
Build LCAT Rate Database from BLS and other sources

This script:
1. Fetches BLS wage data for relevant occupations
2. Converts to contractor rates (apply multiplier)
3. Outputs CSV with labor categories and rate ranges
"""

import csv
import json
from pathlib import Path

# BLS Data (May 2024) - Employee wages (need to convert to contractor rates)
# Source: https://www.bls.gov/oes/2024/may/featured_data.htm
# Contractor multiplier: 1.5-2.0x to account for overhead, G&A, profit

BLS_WAGE_DATA = {
    # SOC Code: (occupation, median_hourly_employee_wage)
    # Computer and Information Technology Occupations
    "15-1252": ("Software Developers", 63.59),  # May 2023
    "15-1251": ("Computer Programmers", 50.15),
    "15-1244": ("Network and Computer Systems Administrators", 44.89),
    "15-1256": ("Software Quality Assurance Analysts and Testers", 48.29),
    "15-1255": ("Web Developers and Digital Interface Designers", 40.01),

    # Data Science / Analytics
    "15-2051": ("Data Scientists", 54.13),  # May 2024 - $112,590 annual
    "15-1211": ("Computer Systems Analysts", 50.34),
    "15-2041": ("Statisticians", 49.08),
    "15-1231": ("Computer Network Support Specialists", 32.77),

    # Management / Business
    "11-3021": ("Computer and Information Systems Managers", 81.29),
    "13-1111": ("Management Analysts", 48.09),
    "13-1161": ("Market Research Analysts and Marketing Specialists", 35.81),
    "11-9199": ("Managers, All Other", 57.69),

    # Research / Advanced
    "15-1221": ("Computer and Information Research Scientists", 73.03),  # PhD level
    "15-1299": ("Computer Occupations, All Other", 47.68),

    # Administrative
    "43-6014": ("Secretaries and Administrative Assistants", 21.27),
    "11-3051": ("Industrial Production Managers", 56.48),
    "43-1011": ("First-Line Supervisors of Office Support Workers", 31.02),
}

# Standard contractor rate multipliers
MULTIPLIERS = {
    "low": 1.5,   # Conservative estimate
    "median": 1.75,  # Standard multiplier
    "high": 2.0   # Premium/specialized work
}

# Labor category mapping (BLS SOC to Government LCATs)
LCAT_MAPPING = {
    # Software Development
    "Software Developer I": {
        "soc_code": "15-1252",
        "experience": "0-3 years",
        "multiplier": "low"
    },
    "Software Developer II": {
        "soc_code": "15-1252",
        "experience": "3-7 years",
        "multiplier": "median"
    },
    "Software Developer III": {
        "soc_code": "15-1252",
        "experience": "7+ years",
        "multiplier": "high"
    },
    "Senior Software Engineer": {
        "soc_code": "15-1252",
        "experience": "10+ years",
        "multiplier": "high"
    },

    # Data Science
    "Data Scientist I": {
        "soc_code": "15-2051",
        "experience": "0-3 years",
        "multiplier": "median"
    },
    "Data Scientist II": {
        "soc_code": "15-2051",
        "experience": "3-7 years",
        "multiplier": "high"
    },
    "Data Scientist III": {
        "soc_code": "15-2051",
        "experience": "7+ years",
        "multiplier": "high"
    },
    "AI/ML Engineer": {
        "soc_code": "15-1221",  # Research scientists (closer match)
        "experience": "5+ years",
        "multiplier": "high"
    },

    # Business Analysts
    "Business Analyst I": {
        "soc_code": "15-1211",
        "experience": "0-3 years",
        "multiplier": "low"
    },
    "Business Analyst II": {
        "soc_code": "15-1211",
        "experience": "3-7 years",
        "multiplier": "median"
    },
    "Senior Business Analyst": {
        "soc_code": "15-1211",
        "experience": "7+ years",
        "multiplier": "high"
    },

    # Management Consultants
    "Management Consultant": {
        "soc_code": "13-1111",
        "experience": "5+ years",
        "multiplier": "high"
    },
    "Strategic Advisor": {
        "soc_code": "13-1111",
        "experience": "10+ years",
        "multiplier": "high"
    },

    # Program Managers
    "Program Manager I": {
        "soc_code": "11-3021",
        "experience": "3-7 years",
        "multiplier": "median"
    },
    "Program Manager II": {
        "soc_code": "11-3021",
        "experience": "7+ years",
        "multiplier": "high"
    },

    # Administrative
    "Administrative Support": {
        "soc_code": "43-6014",
        "experience": "Any",
        "multiplier": "low"
    },
}


def calculate_contractor_rates(employee_wage: float, multiplier_type: str) -> dict:
    """Calculate contractor rate range from employee wage."""
    multiplier = MULTIPLIERS[multiplier_type]

    # Base calculation
    base_rate = employee_wage * multiplier

    # Add some variance (±15%) to create realistic range
    min_rate = base_rate * 0.85
    median_rate = base_rate
    max_rate = base_rate * 1.15

    return {
        "min": round(min_rate, 2),
        "median": round(median_rate, 2),
        "max": round(max_rate, 2)
    }


def build_lcat_database():
    """Build complete LCAT database with rates."""
    database = []

    for lcat_name, mapping in LCAT_MAPPING.items():
        soc_code = mapping["soc_code"]
        occupation, employee_wage = BLS_WAGE_DATA[soc_code]
        multiplier_type = mapping["multiplier"]

        # Calculate contractor rates
        rates = calculate_contractor_rates(employee_wage, multiplier_type)

        database.append({
            "labor_category": lcat_name,
            "experience_level": mapping["experience"],
            "soc_code": soc_code,
            "bls_occupation": occupation,
            "bls_employee_wage": employee_wage,
            "contractor_multiplier": MULTIPLIERS[multiplier_type],
            "min_rate": rates["min"],
            "median_rate": rates["median"],
            "max_rate": rates["max"],
            "data_source": "BLS May 2024 (converted to contractor rates)",
            "notes": f"{multiplier_type} multiplier applied to BLS employee wage"
        })

    return database


def save_to_csv(database: list, filename: str = "lcat_rate_benchmarks.csv"):
    """Save database to CSV file."""
    if not database:
        print("No data to save")
        return

    fieldnames = database[0].keys()

    with open(filename, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(database)

    print(f"Saved {len(database)} labor categories to {filename}")


def save_to_json(database: list, filename: str = "lcat_rate_benchmarks.json"):
    """Save database to JSON file."""
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(database, f, indent=2)

    print(f"Saved {len(database)} labor categories to {filename}")


def create_summary_report(database: list):
    """Print summary statistics."""
    print("\n" + "=" * 80)
    print("LCAT RATE DATABASE SUMMARY")
    print("=" * 80)
    print(f"\nTotal Labor Categories: {len(database)}")
    print(f"Data Source: BLS Occupational Employment Statistics (May 2024)")
    print(f"Contractor Multiplier: 1.5x - 2.0x employee wages")

    print("\n" + "-" * 80)
    print("RATE RANGES BY CATEGORY:")
    print("-" * 80)

    # Group by broad category
    categories = {
        "Software Development": [],
        "Data Science": [],
        "Business Analysis": [],
        "Management": [],
        "Administrative": []
    }

    for item in database:
        lcat = item["labor_category"]
        if "Developer" in lcat or "Engineer" in lcat and "Data" not in lcat:
            categories["Software Development"].append(item)
        elif "Data" in lcat or "AI" in lcat or "ML" in lcat:
            categories["Data Science"].append(item)
        elif "Analyst" in lcat:
            categories["Business Analysis"].append(item)
        elif "Manager" in lcat or "Consultant" in lcat or "Advisor" in lcat:
            categories["Management"].append(item)
        else:
            categories["Administrative"].append(item)

    for category_name, items in categories.items():
        if items:
            print(f"\n{category_name}:")
            for item in items:
                print(f"  {item['labor_category']:35} ${item['min_rate']:6.2f} - ${item['max_rate']:6.2f} (median: ${item['median_rate']:6.2f})")


def main():
    print("Building LCAT Rate Database from BLS data...\n")

    # Build database
    database = build_lcat_database()

    # Save to files
    save_to_csv(database)
    save_to_json(database)

    # Print summary
    create_summary_report(database)

    print("\n" + "=" * 80)
    print("FILES CREATED:")
    print("=" * 80)
    print("  • lcat_rate_benchmarks.csv  - Spreadsheet format")
    print("  • lcat_rate_benchmarks.json - JSON format for code")
    print("\nNOTE: These rates are based on BLS employee wages with 1.5-2.0x")
    print("      contractor multiplier. For GSA official rates, see LCAT_RATE_SOURCES.md")
    print("=" * 80)


if __name__ == "__main__":
    main()

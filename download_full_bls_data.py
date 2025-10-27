#!/usr/bin/env python3
"""
Download FULL BLS Occupational Employment Statistics database

This will get ALL occupations from BLS, not just a subset.
BLS releases data as Excel/CSV files that we can download directly.
"""

import requests
import csv
from pathlib import Path

# BLS publishes full OES data in downloadable format
# May 2024 data: https://www.bls.gov/oes/tables.htm

BLS_DATA_URL = "https://www.bls.gov/oes/special.requests/oesm24nat.zip"

def download_bls_data():
    """
    Download full BLS OES data file.

    The file contains ALL occupations with:
    - SOC code
    - Occupation title
    - Employment estimate
    - Mean wage
    - Median wage
    - Entry level wage
    - Experienced level wage
    """
    print("Downloading full BLS OES database (May 2024)...")
    print(f"URL: {BLS_DATA_URL}")
    print("File size: ~5-10 MB")
    print("")

    try:
        response = requests.get(BLS_DATA_URL, timeout=60)
        response.raise_for_status()

        # Save ZIP file
        zip_path = Path("bls_oes_may2024_national.zip")
        with open(zip_path, 'wb') as f:
            f.write(response.content)

        print(f"Downloaded: {zip_path}")
        print(f"Size: {len(response.content) / 1024 / 1024:.2f} MB")

        # Extract ZIP
        import zipfile
        with zipfile.ZipFile(zip_path, 'r') as zip_ref:
            zip_ref.extractall("bls_data")
            print(f"Extracted to: bls_data/")
            print(f"Files: {zip_ref.namelist()}")

        return True

    except Exception as e:
        print(f"Error downloading: {e}")
        print("")
        print("ALTERNATIVE: Manual download")
        print("1. Go to: https://www.bls.gov/oes/tables.htm")
        print("2. Download: 'National Occupational Employment and Wage Estimates'")
        print("3. Look for Excel file with name like 'national_M2024_dl.xlsx'")
        print("4. Save to this directory")
        return False


def parse_bls_excel():
    """Parse BLS Excel file and convert to our format."""
    import pandas as pd

    print("\nParsing BLS data...")

    # BLS typically has files like: oesm24nat/national_M2024_dl.xlsx
    excel_files = list(Path("bls_data").glob("*.xlsx"))

    if not excel_files:
        print("No Excel files found. Checking for TXT files...")
        txt_files = list(Path("bls_data").glob("*.txt"))
        if txt_files:
            return parse_bls_txt(txt_files[0])
        else:
            print("Error: No data files found")
            return []

    excel_file = excel_files[0]
    print(f"Reading: {excel_file}")

    # BLS files typically have occupation data starting after header rows
    df = pd.read_excel(excel_file)

    occupations = []

    for _, row in df.iterrows():
        # BLS columns (vary by year, but typically):
        # OCC_CODE, OCC_TITLE, H_MEAN (mean hourly wage), H_MEDIAN, etc.

        try:
            soc_code = str(row.get('OCC_CODE', '')).strip()
            title = str(row.get('OCC_TITLE', '')).strip()
            hourly_mean = row.get('H_MEAN', 0)
            hourly_median = row.get('H_MEDIAN', 0)
            annual_median = row.get('A_MEDIAN', 0)

            # Skip if no wage data
            if not hourly_median and not annual_median:
                continue

            # Convert annual to hourly if needed
            if not hourly_median and annual_median:
                hourly_median = annual_median / 2080

            occupations.append({
                'soc_code': soc_code,
                'occupation': title,
                'hourly_mean': hourly_mean if hourly_mean else '',
                'hourly_median': hourly_median if hourly_median else '',
                'annual_median': annual_median if annual_median else ''
            })

        except Exception as e:
            continue  # Skip rows with parsing errors

    print(f"Parsed {len(occupations)} occupations")
    return occupations


def parse_bls_txt(txt_file: Path):
    """Parse BLS TXT format (tab-delimited)."""
    print(f"Reading TXT file: {txt_file}")

    occupations = []

    with open(txt_file, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f, delimiter='\t')

        for row in reader:
            try:
                soc_code = row.get('OCC_CODE', '').strip()
                title = row.get('OCC_TITLE', '').strip()

                # Get median hourly wage
                hourly_median = row.get('H_MEDIAN', '').strip()
                if hourly_median == '*' or hourly_median == '#':
                    hourly_median = ''

                # Get annual median
                annual_median = row.get('A_MEDIAN', '').strip()
                if annual_median == '*' or annual_median == '#':
                    annual_median = ''

                # Skip if no data
                if not hourly_median and not annual_median:
                    continue

                # Convert to float
                try:
                    hourly_median = float(hourly_median) if hourly_median else 0
                except:
                    hourly_median = 0

                try:
                    annual_median = float(annual_median) if annual_median else 0
                except:
                    annual_median = 0

                # Calculate hourly from annual if needed
                if not hourly_median and annual_median:
                    hourly_median = annual_median / 2080

                if hourly_median:
                    occupations.append({
                        'soc_code': soc_code,
                        'occupation': title,
                        'hourly_median': round(hourly_median, 2),
                        'annual_median': int(annual_median) if annual_median else ''
                    })

            except Exception as e:
                continue

    print(f"Parsed {len(occupations)} occupations from TXT")
    return occupations


def add_contractor_rates(occupations: list):
    """Add contractor rate calculations to each occupation."""
    # Standard multipliers
    multipliers = {
        'low': 1.5,
        'median': 1.75,
        'high': 2.0
    }

    enhanced = []

    for occ in occupations:
        employee_wage = occ.get('hourly_median', 0)

        if not employee_wage:
            continue

        # Calculate contractor rates for each multiplier
        for mult_name, mult_value in multipliers.items():
            contractor_median = round(employee_wage * mult_value, 2)
            contractor_min = round(contractor_median * 0.85, 2)
            contractor_max = round(contractor_median * 1.15, 2)

            enhanced.append({
                'soc_code': occ['soc_code'],
                'occupation': occ['occupation'],
                'bls_hourly_median': employee_wage,
                'bls_annual_median': occ.get('annual_median', ''),
                'contractor_level': mult_name,
                'contractor_multiplier': mult_value,
                'contractor_min_rate': contractor_min,
                'contractor_median_rate': contractor_median,
                'contractor_max_rate': contractor_max,
                'data_source': 'BLS OES May 2024'
            })

    return enhanced


def save_to_csv(data: list, filename: str = "bls_full_lcat_database.csv"):
    """Save to CSV."""
    if not data:
        print("No data to save")
        return

    with open(filename, 'w', newline='', encoding='utf-8') as f:
        fieldnames = data[0].keys()
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(data)

    print(f"Saved {len(data)} rows to {filename}")


def main():
    print("=" * 80)
    print("BLS FULL DATABASE DOWNLOADER")
    print("=" * 80)
    print("")

    # Step 1: Download BLS data
    success = download_bls_data()

    if not success:
        print("\nManual download required. After downloading:")
        print("1. Place BLS file in 'bls_data/' folder")
        print("2. Run this script again")
        return

    # Step 2: Parse BLS data
    occupations = parse_bls_excel()

    if not occupations:
        print("Error: Could not parse BLS data")
        return

    # Step 3: Add contractor rates
    print("\nCalculating contractor rates...")
    enhanced = add_contractor_rates(occupations)

    print(f"Generated {len(enhanced)} contractor rate entries")

    # Step 4: Save to CSV
    save_to_csv(enhanced)

    print("\n" + "=" * 80)
    print("COMPLETE!")
    print("=" * 80)
    print(f"File created: bls_full_lcat_database.csv")
    print(f"Total occupations: {len(occupations)}")
    print(f"Total rate entries: {len(enhanced)} (with low/median/high multipliers)")
    print("\nYou can now:")
    print("1. Open in Excel/Sheets to browse all occupations")
    print("2. Use for rate validation in contracts")
    print("3. Search by SOC code or occupation name")
    print("=" * 80)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""
Quick setup test for DOGE Contract Scorer
Verifies all dependencies and API key are configured correctly
"""

import sys
import os


def test_imports():
    """Test that all required packages are installed"""
    print("Testing imports...")

    try:
        import pdfplumber
        print("  ✓ pdfplumber installed")
    except ImportError:
        print("  ✗ pdfplumber not installed")
        print("    Fix: poetry add pdfplumber  OR  pip install pdfplumber")
        return False

    try:
        import anthropic
        print("  ✓ anthropic installed")
    except ImportError:
        print("  ✗ anthropic not installed")
        print("    Fix: poetry add anthropic  OR  pip install anthropic")
        return False

    try:
        import dotenv
        print("  ✓ python-dotenv installed")
    except ImportError:
        print("  ✗ python-dotenv not installed")
        print("    Fix: poetry add python-dotenv  OR  pip install python-dotenv")
        return False

    return True


def test_api_key():
    """Test that ANTHROPIC_API_KEY is configured"""
    print("\nTesting API key configuration...")

    from dotenv import load_dotenv
    load_dotenv()

    api_key = os.getenv("ANTHROPIC_API_KEY")

    if not api_key:
        print("  ✗ ANTHROPIC_API_KEY not found")
        print("    Fix: Create .env file with ANTHROPIC_API_KEY=your_key_here")
        print("    Or: export ANTHROPIC_API_KEY=your_key_here")
        return False

    if api_key.startswith("sk-ant-"):
        print("  ✓ ANTHROPIC_API_KEY configured (starts with sk-ant-)")
    else:
        print("  ⚠ ANTHROPIC_API_KEY found but format looks wrong")
        print("    Expected format: sk-ant-...")
        return False

    return True


def test_api_connection():
    """Test that we can connect to Claude API"""
    print("\nTesting Claude API connection...")

    try:
        from anthropic import Anthropic
        from dotenv import load_dotenv
        load_dotenv()

        client = Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

        # Try a minimal API call
        message = client.messages.create(
            model="claude-sonnet-4-20250514",
            max_tokens=50,
            messages=[{"role": "user", "content": "Say 'API test successful'"}]
        )

        response = message.content[0].text
        print(f"  ✓ API connection successful")
        print(f"    Response: {response[:50]}...")
        print(f"    Tokens used: {message.usage.input_tokens + message.usage.output_tokens}")

        return True

    except Exception as e:
        print(f"  ✗ API connection failed: {str(e)}")
        return False


def test_file_access():
    """Test that we can access the script files"""
    print("\nTesting file access...")

    files_to_check = [
        "contract_doge_scorer.py",
        "DOGE_SCORER_README.md",
        "TOOL_COMPARISON.md"
    ]

    all_exist = True
    for filename in files_to_check:
        if os.path.exists(filename):
            print(f"  ✓ {filename} found")
        else:
            print(f"  ✗ {filename} not found")
            all_exist = False

    return all_exist


def create_sample_contract_text():
    """Create a sample contract for testing"""
    sample = """
    CONTRACT NUMBER: TEST-2025-001

    STATEMENT OF WORK

    The contractor shall provide information technology support services as needed
    to support the agency's mission requirements. Services may include, but are not
    limited to, system administration, help desk support, and other technical
    assistance as directed by the Contracting Officer's Representative.

    PERIOD OF PERFORMANCE
    Base period: 12 months from date of award
    Option periods: Four 12-month option periods

    PRICING
    Labor Category: IT Support Specialist
    Hourly Rate: $150/hour
    Estimated hours: 2,000 hours per year

    This is a sole source award to ACME Technology Solutions, LLC.
    """
    return sample


def test_analysis_logic():
    """Test that we can analyze text (without requiring a PDF)"""
    print("\nTesting analysis logic (quick test)...")

    try:
        from dotenv import load_dotenv
        from anthropic import Anthropic
        import json

        load_dotenv()
        client = Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

        sample_text = create_sample_contract_text()

        prompt = """Analyze this contract excerpt and provide a 1-10 efficiency score.
        Output JSON: {"score": <number>, "reason": "brief explanation"}

        CONTRACT:
        """ + sample_text

        message = client.messages.create(
            model="claude-sonnet-4-20250514",
            max_tokens=200,
            messages=[{"role": "user", "content": prompt}]
        )

        response = message.content[0].text

        # Try to parse JSON
        try:
            result = json.loads(response)
            score = result.get('score', 'N/A')
            reason = result.get('reason', 'N/A')
            print(f"  ✓ Analysis successful")
            print(f"    Sample score: {score}/10")
            print(f"    Reason: {reason[:80]}...")
        except:
            print(f"  ✓ Analysis returned (JSON parse skipped for test)")
            print(f"    Response: {response[:100]}...")

        return True

    except Exception as e:
        print(f"  ✗ Analysis test failed: {str(e)}")
        return False


def print_summary(results):
    """Print summary of test results"""
    print("\n" + "=" * 80)
    print("SETUP TEST SUMMARY")
    print("=" * 80)

    all_passed = all(results.values())

    for test_name, passed in results.items():
        status = "✓ PASS" if passed else "✗ FAIL"
        print(f"{status}: {test_name}")

    print("=" * 80)

    if all_passed:
        print("\n🎉 All tests passed! You're ready to analyze contracts.")
        print("\nNext steps:")
        print("  1. Get a sample contract PDF")
        print("  2. Run: python contract_doge_scorer.py sample.pdf")
        print("  3. Review the efficiency score and findings")
        print("\nFor help, see: DOGE_SCORER_README.md")
    else:
        print("\n⚠️  Some tests failed. Please fix the issues above before continuing.")
        print("\nCommon fixes:")
        print("  - Install dependencies: poetry add anthropic pdfplumber python-dotenv")
        print("  - Set API key: echo 'ANTHROPIC_API_KEY=your_key' > .env")
        print("  - Verify API key is valid (should start with sk-ant-)")

    return all_passed


def main():
    print("=" * 80)
    print("DOGE CONTRACT SCORER - SETUP TEST")
    print("=" * 80)
    print("\nThis will verify your environment is ready for contract analysis.\n")

    results = {}

    # Run tests
    results["Imports"] = test_imports()

    if results["Imports"]:
        results["API Key"] = test_api_key()

        if results["API Key"]:
            results["API Connection"] = test_api_connection()
            results["Analysis Logic"] = test_analysis_logic()
        else:
            results["API Connection"] = False
            results["Analysis Logic"] = False
    else:
        results["API Key"] = False
        results["API Connection"] = False
        results["Analysis Logic"] = False

    results["File Access"] = test_file_access()

    # Print summary
    all_passed = print_summary(results)

    sys.exit(0 if all_passed else 1)


if __name__ == "__main__":
    main()

"""Simple menu for beginners: run tests, quality report, bug demo or Excel report."""
import subprocess
import sys

OPTIONS = {
    "1": ("Run automated tests (pytest)", [sys.executable, "-m", "pytest", "-v"]),
    "2": ("Create HTML data quality report", [sys.executable, "-m", "src.quality_checks"]),
    "3": ("Inject 10 sample bugs and check detection", [sys.executable, "-m", "src.bug_injector"]),
    "4": ("Create Excel quality report", [sys.executable, "-m", "src.export_quality_excel"]),
    "5": ("Check Power BI KPIs against MySQL", [sys.executable, "-m", "src.validate_kpis"]),
    "6": ("Run SQL data-quality checks in MySQL", [sys.executable, "-m", "src.sql_quality_checks"]),
}

def main():
    print("\nDATAGUARD QA - AMAZON INDIA SALES")
    for key, (label, _) in OPTIONS.items():
        print(f"{key}. {label}")
    print("0. Exit")
    choice = input("\nChoose an option: ").strip()
    if choice == "0":
        print("Goodbye!")
        return
    if choice not in OPTIONS:
        print("Please choose one of the listed numbers.")
        return
    label, command = OPTIONS[choice]
    print(f"\nRunning: {label}\n")
    result = subprocess.run(command)
    if result.returncode == 0:
        print("\nFinished successfully.")
    else:
        print("\nThis check reported an error. Read the message above.")
        raise SystemExit(result.returncode)

if __name__ == "__main__":
    main()

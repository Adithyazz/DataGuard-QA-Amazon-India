"""Create ten disposable defective Amazon CSV samples and verify detection."""
from pathlib import Path
import pandas as pd
from src.data_validation import validate_amazon_sales

ROOT=Path(__file__).resolve().parent.parent
RAW=ROOT/"data"/"raw"
OUT=ROOT/"data"/"bug_samples"
REPORTS=ROOT/"reports"

def main():
    source=RAW/"Amazon Sale Report.csv"
    if not source.exists():
        raise FileNotFoundError(f"Dataset not found: {source}")
    original=pd.read_csv(source,dtype="string").head(100).copy()
    cases=[
        ("BUG-01","Missing Order ID",lambda d:d.assign(**{"Order ID":None}),"High"),
        ("BUG-02","Invalid date",lambda d:d.assign(Date="not-a-date"),"Medium"),
        ("BUG-03","Negative quantity",lambda d:d.assign(Qty="-1"),"High"),
        ("BUG-04","Fractional quantity",lambda d:d.assign(Qty="1.5"),"Medium"),
        ("BUG-05","Negative amount",lambda d:d.assign(Amount="-99.99"),"High"),
        ("BUG-06","Non-numeric amount",lambda d:d.assign(Amount="not-money"),"High"),
        ("BUG-07","Unexpected currency",lambda d:d.assign(currency="USD"),"High"),
        ("BUG-08","Unexpected country",lambda d:d.assign(**{"ship-country":"US"}),"Medium"),
        ("BUG-09","Blank order status",lambda d:d.assign(Status=""),"Medium"),
        ("BUG-10","Missing required column",lambda d:d.drop(columns=["Category"]),"High"),
    ]
    OUT.mkdir(parents=True,exist_ok=True); REPORTS.mkdir(exist_ok=True)
    results=[]; jira=[]
    for bug_id,title,mutate,severity in cases:
        broken=mutate(original.copy())
        sample_path=OUT/f"{bug_id.lower()}.csv"
        broken.to_csv(sample_path,index=False)
        try:
            validate_amazon_sales(broken)
            detected=False; actual="Defective sample was accepted"
        except (ValueError,TypeError) as exc:
            detected=True; actual=str(exc)
        results.append({"bug_id":bug_id,"defect":title,"severity":severity,
                        "detected":detected,"actual_result":actual})
        jira.append({"Issue Key":bug_id,"Summary":title,
                     "Steps to Reproduce":f"Run python -m src.bug_injector; inspect {sample_path.relative_to(ROOT)}",
                     "Expected Result":"Validation rejects the defective sample",
                     "Actual Result":actual,"Severity":severity,
                     "Priority":severity,"Status":"Detected" if detected else "Open",
                     "Evidence":str(sample_path.relative_to(ROOT))})
    result=pd.DataFrame(results)
    result.to_csv(REPORTS/"bug_detection_report.csv",index=False)
    pd.DataFrame(jira).to_csv(REPORTS/"jira_defects_import.csv",index=False)
    print(result.to_string(index=False))
    if not result["detected"].all():
        raise SystemExit("At least one seeded defect escaped validation.")
    print("All 10 seeded defects were detected.")

if __name__=="__main__":
    main()

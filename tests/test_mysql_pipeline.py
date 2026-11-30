from pathlib import Path
from src.quality_checks import run_quality_checks

def test_mysql_stack_declared():
    req=Path("requirements.txt").read_text(encoding="utf-8")
    assert "SQLAlchemy" in req
    assert "PyMySQL" in req


def test_amazon_csv_is_configured():
    from pathlib import Path

    dataset_path = Path("data/raw") / "Amazon Sale Report.csv"

    if not dataset_path.exists():
        import pytest
        pytest.skip("Original dataset is intentionally excluded from GitHub.")
    
    assert dataset_path.is_file()


def test_quality_checks_report_missing_file(tmp_path):
    result=run_quality_checks(tmp_path)
    assert set(result["status"]) == {"FAIL"}
    assert result.iloc[0]["check"] == "file_exists"

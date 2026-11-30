"""MySQL integration checks. Set RUN_MYSQL_TESTS=1 after loading the project data."""
import os
import pytest

pytestmark = pytest.mark.skipif(
    os.getenv("RUN_MYSQL_TESTS") != "1",
    reason="Set RUN_MYSQL_TESTS=1 after loading staging and warehouse tables into MySQL.",
)

def test_all_mysql_sql_quality_checks_pass():
    from src.sql_quality_checks import run_sql_quality_checks
    results = run_sql_quality_checks()
    failed = [item for item in results if item["status"] == "FAIL"]
    assert not failed, f"MySQL data-quality checks failed: {failed}"

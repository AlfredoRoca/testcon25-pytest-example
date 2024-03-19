import pytest
import inspect
from pytest_xray.evidence import text


# A simple fixture that prints that tests are starting
@pytest.fixture(autouse=True)
def log_start():
    print("Test Starting!")

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    evidences = getattr(report, "evidences", [])
    test_code = inspect.getsource(item.function)
    evidences.append(text(data=test_code, filename=f"test_code_{item.name}.py"))
    evidences.append(text(data=f"{report}", filename=f"report_{item.name}.txt"))
    report.evidences = evidences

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


def pytest_addoption(parser):
    print("Define pytest --test-cases")
    parser.addoption(
        "--test-cases",
        action="store",
        default=None,
        help="Run only specified tests (comma-separated).",
    )


@pytest.hookimpl
def pytest_collection_modifyitems(config, items):
    def filter_test_cases(item):
        xray_marker = item.get_closest_marker("xray")
        # Check if there is an Xray marker
        if not xray_marker:
            return False
        return True if xray_marker.args[0] in selected_test_cases_option else False
    # Get the custom marker from the command line
    if config.getoption("--test-cases"):
        selected_test_cases_option = config.getoption("--test-cases").split(",")
        selected_test_cases = list(
            filter(lambda test_case: filter_test_cases(test_case), items)
        )
        items[:] = selected_test_cases

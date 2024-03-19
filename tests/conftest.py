# A simple conftest file for pytest
# By Nick from CoffeeBeforeArch
import pytest


# A simple fixture that prints that tests are starting
@pytest.fixture(autouse=True)
def log_start():
    print("Test Starting!")


# @pytest.fixture(scope="session")
# def cli_output(request) -> Generator:
#     """
#     pytest fixture for running a cli command
#     and obtaining the output.
#     """
#     params = request.param
#     output = run_cli(**params)
#     log_string = ""
#     if output["stdout"]:
#         log_string += output["stdout"]
#     if output["stderr"]:
#         log_string += output["stderr"]
#     # Store the stdout and cli command in the pytest session
#     request.node.session.stdout_capture = log_string
#     request.node.session.test_command = " \\ \n".join(output["cmd"])
#     yield output
#
#
# @pytest.hookimpl(hookwrapper=True)
# def pytest_runtest_makereport(item, call):
#     outcome = yield
#     report = outcome.get_result()
#     evidences = getattr(report, "evidences", [])
#     if report.when == "call":
#         if not hasattr(report, "wasxfail"):
#             test_code = inspect.getsource(item.function)
#             command = item.session.test_command
#             test_code_with_command = test_code + "\n\nTest Command:\n\n" + command
#             test_name = item.name
#             evidences.append(
#                 evidence.text(
#                     data=test_code_with_command, filename=f"test_code_{test_name}.txt"
#                 )
#             )
#             log_string = item.session.stdout_capture
#             evidences.append(
#                 Evidence.text(data=log_string, filename=f"log_{test_name}.txt")
#             )
#             report.evidences = evidences

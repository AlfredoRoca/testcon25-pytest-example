import requests
import os

BASE_URL_REST = "https://xray.cloud.getxray.app/api/v1"
BASE_URL_GRAPHQL = "https://xray.cloud.getxray.app/api/v2/graphql"


def get_jira_keys():
    access_token = get_token(os.environ["XRAY_CLIENT_ID"], os.environ["XRAY_CLIENT_SECRET"])
    jira_keys = get_test_keys_from_execution(os.environ["TEST_EXECUTION_ID"], access_token)
    jira_key_filters = ",".join(jira_keys)
    print(jira_key_filters)


def get_token(client_id, client_secret):
    auth_url = f"{BASE_URL_REST}/authenticate"
    auth_data = {"client_id": client_id, "client_secret": client_secret}
    data = make_post_request(auth_url, {}, auth_data)
    access_token = data.strip('"')
    return access_token


def get_test_keys_from_execution(test_exec_key, access_token):
    test_issue_ids = get_test_issues(test_exec_key, access_token)
    jira_keys = get_jira_keys_from_issue_ids(test_issue_ids, access_token)
    return jira_keys


def get_test_issues(test_exec_key, access_token):
    headers = {"Authorization": f"Bearer {access_token}"}
    # fetch the tests issue ids associated with the test execution
    test_exec_query = """
    query TestExecutionQuery($testExecKey: String!) {
        getTestExecution(issueId: $testExecKey) {
            tests(limit: 100) {
                results {
                    issueId
                }
            }
        }
    }
    """
    variables = {"testExecKey": test_exec_key}
    data = make_post_request(
        BASE_URL_GRAPHQL,
        headers,
        {"query": test_exec_query, "variables": variables},
    )
    test_issues = data["data"]["getTestExecution"]["tests"]["results"]
    test_issue_ids = [issue["issueId"] for issue in test_issues]
    return test_issue_ids


def get_jira_keys_from_issue_ids(test_issue_ids, access_token):
    headers = {"Authorization": f"Bearer {access_token}"}
    # fetch test details (jira keys) using GetTestsByIds query
    test_details_query = """
    query GetTestsByIds($issueIds: [String]) {
        getTests(issueIds: $issueIds, limit: 100) {
            total
            start
            limit
            results {
                issueId
                testType {
                    name
                }
                status {
                    name
                }
                jira(fields: ["key"])
            }
        }
    }
    """
    variables = {"issueIds": test_issue_ids}
    data = make_post_request(
        BASE_URL_GRAPHQL,
        headers,
        {"query": test_details_query, "variables": variables},
    )
    test_details = data["data"]["getTests"]["results"]
    jira_keys = [test["jira"]["key"] for test in test_details]
    return jira_keys


def make_post_request(url, headers, payload):
    response = requests.post(url, headers=headers, json=payload)
    return response.json()


# run
if __name__ == "__main__":
    get_jira_keys()

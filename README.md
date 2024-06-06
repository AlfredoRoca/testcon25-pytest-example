# Devops-pytest-xray

### How to run it

Firstly need to define env variables:
```
export XRAY_API_BASE_URL=https://xray.cloud.getxray.app
export XRAY_CLIENT_ID=<xray-client-id>
export XRAY_CLIENT_SECRET=<xray-client-secret>
export TEST_EXECUTION_ID=DXJ-3
export SNAPSHOTS_WEB_REQUEST_URL="<snapshot-url>"
export SNAPSHOTS_APIKEY=<snapshot-apikey>
```

Run the commands:
```
JIRA_KEY_FILTERS=$(python tests/get_jira_keys.py)
pytest -s --log-cli-level INFO --jira-xray --cloud --execution "DXJ-6" --client-secret-auth --test-cases "$JIRA_KEY_FILTERS" tests
python tests/take_snapshot.py
```

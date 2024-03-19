# Devops-pytest-xray

### How to run it

Firstly need to define env variables:
```
export XRAY_API_BASE_URL=https://xray.cloud.getxray.app
export XRAY_CLIENT_ID=
export XRAY_CLIENT_SECRET=
```

Run the command: `pytest -s --log-cli-level INFO --jira-xray --cloud --execution "DXJ-3" --client-secret-auth tests`

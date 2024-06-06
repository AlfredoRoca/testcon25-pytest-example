import requests
import os


def take_snapshot():
    print("Start taking snapshot...")
    url = os.environ["SNAPSHOTS_WEB_REQUEST_URL"]
    headers = {"jira-snapshots-api-key": os.environ["SNAPSHOTS_APIKEY"]}
    response = requests.post(url, headers=headers)
    if response.status_code == 200:
        print("Snapshot have been taken successfully!")
    else:
        print(f"Error on taking snapshot: {response.status_code}")


# run
if __name__ == "__main__":
    take_snapshot()

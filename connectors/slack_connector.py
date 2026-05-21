import json


def fetch_slack_threads():
    with open("../../data/slack_threads.json", "r") as f:
        return json.load(f)
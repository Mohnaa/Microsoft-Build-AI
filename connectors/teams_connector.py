import json


def fetch_teams_messages():
    with open("../../data/teams_messages.json", "r") as f:
        return json.load(f)
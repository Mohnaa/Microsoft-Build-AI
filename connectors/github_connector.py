import json


def fetch_github_prs():
    with open("../../data/github_prs.json", "r") as f:
        return json.load(f)
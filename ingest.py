from database import SessionLocal, engine
from models import Base, Knowledge

from connectors.teams_connector import fetch_teams_messages
from connectors.slack_connector import fetch_slack_threads
from connectors.github_connector import fetch_github_prs

Base.metadata.create_all(bind=engine)


def ingest_data():
    db = SessionLocal()

    teams_data = fetch_teams_messages()
    slack_data = fetch_slack_threads()
    github_data = fetch_github_prs()

    all_data = teams_data + slack_data + github_data

    for item in all_data:
        record = Knowledge(
            source=item["source"],
            author=item["author"],
            channel=item["channel"],
            content=item["content"],
            timestamp=item["timestamp"]
        )

        db.add(record)

    db.commit()
    db.close()

    print("Data ingested successfully.")


if __name__ == "__main__":
    ingest_data()
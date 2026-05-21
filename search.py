from sqlalchemy.orm import Session
from models import Knowledge


def search_knowledge(db: Session, query: str):
    return db.query(Knowledge).filter(
        Knowledge.content.ilike(f"%{query}%")
    ).all()
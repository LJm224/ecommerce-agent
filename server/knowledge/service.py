from sqlalchemy import select
from sqlalchemy.orm import Session
from server.contracts.tools import Evidence, Hit, Search
from .models import chunks


def search_knowledge(db: Session, args: Search) -> Evidence:
    """Offline keyword baseline; deterministic score, not a probability."""
    stmt = select(chunks)
    if args.product:
        stmt = stmt.where(chunks.c.product == args.product)
    if args.category:
        stmt = stmt.where(chunks.c.category == args.category)
    hits = []
    for row in db.execute(stmt).mappings():
        score = sum(word in args.query for word in row['keywords'].split())
        if score:
            hits.append(Hit(source=row['source'], version=row['version'], snippet=row['snippet'], score=score))
    return Evidence(hits=sorted(hits, key=lambda h: (-h.score, h.source))[:args.limit])

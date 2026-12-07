from uuid import UUID, uuid4

from fastapi import HTTPException
from sqlalchemy import text
from sqlalchemy.engine import Connection

MEMBERSHIP = """
    SELECT role FROM memberships WHERE organization_id = :org AND subject = :subject
"""
VISIBLE_MATTERS = """
    SELECT m.id, m.title FROM matters AS m
    JOIN matter_assignments AS a ON a.organization_id = m.organization_id AND a.matter_id = m.id
    JOIN memberships AS member ON member.organization_id = a.organization_id
        AND member.subject = a.subject
    WHERE m.organization_id = :org AND a.subject = :subject
"""


def organizations(db: Connection, subject: str):
    return (
        db.execute(
            text("""
        SELECT o.id, o.name, m.role FROM organizations AS o
        JOIN memberships AS m ON m.organization_id = o.id
        WHERE m.subject = :subject ORDER BY o.name, o.id
    """),
            {"subject": subject},
        )
        .mappings()
        .all()
    )


def list_matters(db: Connection, org: UUID, subject: str):
    params = {"org": org, "subject": subject}
    if db.execute(text(MEMBERSHIP), params).scalar_one_or_none() is None:
        raise HTTPException(404, "Organization unavailable")
    return (
        db.execute(
            text(VISIBLE_MATTERS + " ORDER BY m.title, m.id LIMIT 100"),
            params,
        )
        .mappings()
        .all()
    )


def get_matter(db: Connection, org: UUID, matter: UUID, subject: str):
    row = (
        db.execute(
            text(VISIBLE_MATTERS + " AND m.id = :matter"),
            {"org": org, "matter": matter, "subject": subject},
        )
        .mappings()
        .one_or_none()
    )
    if row is None:
        raise HTTPException(404, "Matter unavailable")
    return row


def create_matter(db: Connection, org: UUID, subject: str, title: str):
    params = {"org": org, "subject": subject, "matter": uuid4(), "title": title}
    role = db.execute(text(MEMBERSHIP + " FOR SHARE"), params).scalar_one_or_none()
    if role is None:
        raise HTTPException(404, "Organization unavailable")
    if role != "advocate":
        raise HTTPException(403, "Matter creation requires the advocate role")
    db.execute(text("INSERT INTO matters VALUES (:org, :matter, :title)"), params)
    db.execute(text("INSERT INTO matter_assignments VALUES (:org, :matter, :subject)"), params)
    db.execute(
        text("""
        INSERT INTO audit_events (organization_id, matter_id, subject, action)
        VALUES (:org, :matter, :subject, 'matter.created')
    """),
        params,
    )
    return {"id": params["matter"], "title": title}

"""Run against a migrated and seeded synthetic database with RUN_POSTGRES_TESTS=1."""

import os
from uuid import UUID

import pytest
from fastapi import HTTPException
from sqlalchemy import text
from sqlalchemy.exc import IntegrityError

from apps.api import matters
from apps.api.config import database_engine

pytestmark = pytest.mark.skipif(
    os.getenv("RUN_POSTGRES_TESTS") != "1",
    reason="requires the seeded synthetic PostgreSQL database",
)
ALPHA = "00000000-0000-4000-8000-000000000001"
BRAVO = "00000000-0000-4000-8000-000000000002"
ALPHA_ORG = UUID("00000000-0000-4000-9000-000000000001")
BRAVO_ORG = UUID("00000000-0000-4000-9000-000000000002")
BRAVO_MATTER = UUID("00000000-0000-4000-9000-000000000004")


@pytest.fixture
def db():
    engine = database_engine()
    try:
        with engine.connect() as connection:
            transaction = connection.begin()
            try:
                yield connection
            finally:
                transaction.rollback()
    finally:
        engine.dispose()


def test_creation_and_access_boundaries(db):
    assert [org["id"] for org in matters.organizations(db, ALPHA)] == [ALPHA_ORG]
    assert [org["id"] for org in matters.organizations(db, BRAVO)] == [BRAVO_ORG]

    created = matters.create_matter(db, ALPHA_ORG, ALPHA, "Synthetic audit test")
    matter_id = created["id"]
    assert matters.get_matter(db, ALPHA_ORG, matter_id, ALPHA)["title"] == created["title"]
    audit = db.execute(
        text("SELECT subject, action FROM audit_events WHERE matter_id = :matter"),
        {"matter": matter_id},
    ).one()
    assert tuple(audit) == (ALPHA, "matter.created")

    with pytest.raises(HTTPException) as cross_tenant:
        matters.get_matter(db, ALPHA_ORG, matter_id, BRAVO)
    assert cross_tenant.value.status_code == 404

    with pytest.raises(HTTPException) as unassigned_admin:
        matters.get_matter(db, BRAVO_ORG, BRAVO_MATTER, BRAVO)
    assert unassigned_admin.value.status_code == 404

    with pytest.raises(HTTPException) as denied_create:
        matters.create_matter(db, BRAVO_ORG, BRAVO, "Synthetic denied creation")
    assert denied_create.value.status_code == 403


def test_cross_tenant_assignment_violates_database_constraints(db):
    with pytest.raises(IntegrityError), db.begin_nested():
        db.execute(
            text("INSERT INTO matter_assignments VALUES (:org, :matter, :subject)"),
            {"org": BRAVO_ORG, "matter": BRAVO_MATTER, "subject": ALPHA},
        )


def test_membership_removal_revokes_existing_matter_access(db):
    created = matters.create_matter(db, ALPHA_ORG, ALPHA, "Synthetic revocation test")
    db.execute(
        text("DELETE FROM memberships WHERE organization_id = :org AND subject = :subject"),
        {"org": ALPHA_ORG, "subject": ALPHA},
    )
    assert matters.organizations(db, ALPHA) == []
    with pytest.raises(HTTPException) as read:
        matters.get_matter(db, ALPHA_ORG, created["id"], ALPHA)
    assert read.value.status_code == 404
    with pytest.raises(HTTPException) as write:
        matters.create_matter(db, ALPHA_ORG, ALPHA, "Synthetic denied creation")
    assert write.value.status_code == 404

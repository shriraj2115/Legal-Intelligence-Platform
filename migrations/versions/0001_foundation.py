from alembic import op

revision = "0001"
down_revision = None


def upgrade():
    op.execute("""
        CREATE TABLE organizations (
            id uuid PRIMARY KEY,
            name varchar(150) NOT NULL
        )
    """)
    op.execute("""
        CREATE TABLE memberships (
            organization_id uuid REFERENCES organizations,
            subject varchar(255) NOT NULL,
            role text NOT NULL CHECK (role IN ('admin', 'advocate', 'associate',
                                               'reviewer', 'read_only')),
            PRIMARY KEY (organization_id, subject)
        )
    """)
    op.execute("""
        CREATE TABLE matters (
            organization_id uuid REFERENCES organizations,
            id uuid NOT NULL,
            title varchar(150) NOT NULL,
            PRIMARY KEY (organization_id, id)
        )
    """)
    op.execute("""
        CREATE TABLE matter_assignments (
            organization_id uuid NOT NULL,
            matter_id uuid NOT NULL,
            subject varchar(255) NOT NULL,
            PRIMARY KEY (organization_id, matter_id, subject),
            FOREIGN KEY (organization_id, matter_id) REFERENCES matters ON DELETE CASCADE,
            FOREIGN KEY (organization_id, subject) REFERENCES memberships ON DELETE CASCADE
        )
    """)
    op.execute("""
        CREATE TABLE audit_events (
            id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
            created_at timestamptz NOT NULL DEFAULT now(),
            organization_id uuid NOT NULL,
            matter_id uuid NOT NULL,
            subject varchar(255) NOT NULL,
            action text NOT NULL
        )
    """)


def downgrade():
    for table in ("audit_events", "matter_assignments", "matters", "memberships", "organizations"):
        op.execute(f"DROP TABLE {table}")

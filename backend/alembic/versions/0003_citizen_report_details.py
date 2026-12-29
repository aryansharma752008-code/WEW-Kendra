"""Add geographic hierarchy and citizen-reported severity to reports."""

from alembic import op
import sqlalchemy as sa

revision = "0003_citizen_report_details"
down_revision = "0002_citizen_auth_sessions"
branch_labels = None
depends_on = None


def upgrade():
    op.add_column("citizen_reports", sa.Column("severity", sa.String(20), nullable=True))
    op.add_column("citizen_reports", sa.Column("state", sa.String(120), nullable=True))
    op.add_column("citizen_reports", sa.Column("district", sa.String(120), nullable=True))
    op.add_column("citizen_reports", sa.Column("city", sa.String(160), nullable=True))
    op.drop_constraint("ck_reports_status", "citizen_reports", type_="check")
    op.create_check_constraint("ck_reports_status", "citizen_reports", "status IN ('submitted','under_review','verified','in_progress','resolved','rejected')")
    op.create_check_constraint("ck_reports_severity", "citizen_reports", "severity IN ('low','moderate','high','very_high')")


def downgrade():
    op.drop_constraint("ck_reports_severity", "citizen_reports", type_="check")
    op.drop_constraint("ck_reports_status", "citizen_reports", type_="check")
    op.create_check_constraint("ck_reports_status", "citizen_reports", "status IN ('submitted','under_review','assigned','resolved')")
    for name in ("city", "district", "state", "severity"):
        op.drop_column("citizen_reports", name)

"""Create the initial Peerfolio schema."""

from alembic import op
import sqlalchemy as sa

revision = "0001"
down_revision = None
branch_labels = None
depends_on = None

def upgrade() -> None:
    op.create_table("users", sa.Column("id", sa.Integer(), primary_key=True), sa.Column("name", sa.String(100), nullable=False), sa.Column("email", sa.String(254), nullable=False), sa.Column("password_hash", sa.Text(), nullable=False), sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False), sa.UniqueConstraint("email", name="uq_users_email"))
    op.create_table("projects", sa.Column("id", sa.Integer(), primary_key=True), sa.Column("owner_id", sa.Integer(), nullable=False), sa.Column("title", sa.String(120), nullable=False), sa.Column("description", sa.Text(), nullable=False), sa.Column("project_url", sa.Text(), nullable=False), sa.Column("category", sa.String(50), nullable=False), sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False), sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False), sa.ForeignKeyConstraint(["owner_id"], ["users.id"], name="fk_projects_owner_id_users", ondelete="RESTRICT"), sa.CheckConstraint("char_length(btrim(title)) BETWEEN 3 AND 120", name="ck_projects_title_len"), sa.CheckConstraint("char_length(btrim(description)) BETWEEN 10 AND 2000", name="ck_projects_desc_len"), sa.CheckConstraint("char_length(project_url) <= 2048 AND project_url ~* '^https?://'", name="ck_projects_url_scheme_len"), sa.CheckConstraint("category IN ('web', 'mobile', 'ai-ml', 'systems', 'design', 'other')", name="ck_projects_category_allowed"))
    op.create_index("ix_projects_owner_id", "projects", ["owner_id"])
    op.create_table("feedback", sa.Column("id", sa.Integer(), primary_key=True), sa.Column("project_id", sa.Integer(), nullable=False), sa.Column("author_id", sa.Integer(), nullable=False), sa.Column("content", sa.Text(), nullable=False), sa.Column("is_addressed", sa.Boolean(), server_default=sa.false(), nullable=False), sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False), sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False), sa.ForeignKeyConstraint(["project_id"], ["projects.id"], name="fk_feedback_project_id_projects", ondelete="CASCADE"), sa.ForeignKeyConstraint(["author_id"], ["users.id"], name="fk_feedback_author_id_users", ondelete="RESTRICT"), sa.CheckConstraint("char_length(btrim(content)) BETWEEN 1 AND 1000", name="ck_feedback_content_len"))
    op.create_index("ix_feedback_project_id", "feedback", ["project_id"])
    op.create_index("ix_feedback_author_id", "feedback", ["author_id"])

def downgrade() -> None:
    op.drop_index("ix_feedback_author_id", table_name="feedback")
    op.drop_index("ix_feedback_project_id", table_name="feedback")
    op.drop_table("feedback")
    op.drop_index("ix_projects_owner_id", table_name="projects")
    op.drop_table("projects")
    op.drop_table("users")

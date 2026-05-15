"""initial users vms seed

Revision ID: 001_initial
Revises:
Create Date: 2026-05-11

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa

revision: str = "001_initial"
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "users",
        sa.Column("id", sa.Integer(), autoincrement=True, nullable=False),
        sa.Column("email", sa.String(length=255), nullable=False),
        sa.Column("password_hash", sa.String(length=255), nullable=False),
        sa.Column("is_active", sa.Boolean(), nullable=False, server_default=sa.text("true")),
        sa.Column("activation_key", sa.String(length=64), nullable=True),
        sa.Column("activation_key_expires", sa.DateTime(timezone=True), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("activation_key"),
        sa.UniqueConstraint("email"),
    )
    op.create_index(op.f("ix_users_email"), "users", ["email"], unique=False)

    op.create_table(
        "virtual_machines",
        sa.Column("id", sa.Integer(), autoincrement=True, nullable=False),
        sa.Column("name", sa.String(length=100), nullable=False),
        sa.Column("host", sa.String(length=255), nullable=False),
        sa.Column("port", sa.Integer(), nullable=False),
        sa.Column("protocol", sa.String(length=20), nullable=False),
        sa.Column("is_active", sa.Boolean(), nullable=False, server_default=sa.text("true")),
        sa.Column("current_user_id", sa.Integer(), nullable=True),
        sa.Column("last_used_at", sa.DateTime(timezone=True), nullable=True),
        sa.ForeignKeyConstraint(["current_user_id"], ["users.id"]),
        sa.PrimaryKeyConstraint("id"),
    )

    vms = sa.table(
        "virtual_machines",
        sa.column("name", sa.String),
        sa.column("host", sa.String),
        sa.column("port", sa.Integer),
        sa.column("protocol", sa.String),
        sa.column("is_active", sa.Boolean),
        sa.column("current_user_id", sa.Integer),
        sa.column("last_used_at", sa.DateTime(timezone=True)),
    )
    op.bulk_insert(
        vms,
        [
            {
                "name": "proxy-1",
                "host": "proxy-1.demo.local",
                "port": 1080,
                "protocol": "socks5",
                "is_active": True,
                "current_user_id": None,
                "last_used_at": None,
            },
            {
                "name": "proxy-2",
                "host": "proxy-2.demo.local",
                "port": 8080,
                "protocol": "http",
                "is_active": True,
                "current_user_id": None,
                "last_used_at": None,
            },
            {
                "name": "proxy-3",
                "host": "proxy-3.demo.local",
                "port": 3128,
                "protocol": "http",
                "is_active": True,
                "current_user_id": None,
                "last_used_at": None,
            },
            {
                "name": "proxy-4",
                "host": "proxy-4.demo.local",
                "port": 443,
                "protocol": "https",
                "is_active": True,
                "current_user_id": None,
                "last_used_at": None,
            },
        ],
    )


def downgrade() -> None:
    op.drop_table("virtual_machines")
    op.drop_table("users")

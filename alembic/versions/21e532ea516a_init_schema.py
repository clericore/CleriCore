"""init schema

Revision ID: 21e532ea516a
Revises: 
Create Date: 2025-08-11 11:36:23.751216

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '21e532ea516a'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

def upgrade() -> None:
    from alembic import op
    import sqlalchemy as sa

    op.create_table(
        "users",
        sa.Column("id", sa.Integer(), primary_key=True, nullable=False),
        sa.Column("email", sa.String(), nullable=False),
    )
    op.create_index("ix_users_email", "users", ["email"], unique=True)

def downgrade() -> None:
    from alembic import op
    op.drop_index("ix_users_email", table_name="users")
    op.drop_table("users")
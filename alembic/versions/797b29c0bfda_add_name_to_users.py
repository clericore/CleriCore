"""add name to users

Revision ID: 797b29c0bfda
Revises: 5f1ba97845c0
Create Date: 2025-08-12 13:20:29.827112
"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision: str = "797b29c0bfda"
down_revision: Union[str, Sequence[str], None] = "21e532ea516a"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    from alembic import op
    import sqlalchemy as sa
    op.add_column("users", sa.Column("name", sa.String(length=255), nullable=True))


def downgrade() -> None:
    from alembic import op
    op.drop_column("users", "name") -> None:
    op.drop_column("users", "name")

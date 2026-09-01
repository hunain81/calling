"""Rename the managed model provider id from "dograh" to "zen".

The provider id is stored as a plain string inside JSON configuration blobs
(organization_configurations.value and user_configurations.configuration), not
as a Postgres ENUM, so this is a pure data rewrite.

Only the provider identifier moves. Physical column names that embed the old
brand (organizations.quota_dograh_tokens, used_dograh_tokens) are deliberately
left alone: renaming them buys nothing a user can see and would force every
downstream reader to change at the same instant.

Revision ID: 9f53ec53fab8
Revises: d4b83a1f6c27
"""

from alembic import op

revision = "9f53ec53fab8"
down_revision = "d4b83a1f6c27"
branch_labels = None
depends_on = None


# Rewrites the string "dograh" wherever it appears as a provider id or as the
# configuration mode, in either of the two JSON config stores. asyncpg cannot
# take more than one statement per execute(), so these run individually.
_FORWARD = [
    """UPDATE organization_configurations
          SET value = REPLACE(value::text, '"dograh"', '"zen"')::json
        WHERE value::text LIKE '%"dograh"%'""",
    """UPDATE user_configurations
          SET configuration = REPLACE(configuration::text, '"dograh"', '"zen"')::json
        WHERE configuration::text LIKE '%"dograh"%'""",
]

_BACKWARD = [
    """UPDATE organization_configurations
          SET value = REPLACE(value::text, '"zen"', '"dograh"')::json
        WHERE value::text LIKE '%"zen"%'""",
    """UPDATE user_configurations
          SET configuration = REPLACE(configuration::text, '"zen"', '"dograh"')::json
        WHERE configuration::text LIKE '%"zen"%'""",
]


def upgrade() -> None:
    for stmt in _FORWARD:
        op.execute(stmt)


def downgrade() -> None:
    for stmt in _BACKWARD:
        op.execute(stmt)

from alembic import op
import sqlalchemy as sa

revision = '2a144b7a334d'
down_revision = None
branch_labels = None
depends_on = None


def upgrade():
    op.create_table('autori',
    sa.Column('id', sa.Integer(), nullable=False),
    sa.Column('ime', sa.String(length=50), nullable=False),
    sa.Column('prezime', sa.String(length=50), nullable=False),
    sa.Column('drzava', sa.String(length=50), nullable=True),
    sa.PrimaryKeyConstraint('id')
    )
    op.create_table('clanovi',
    sa.Column('id', sa.Integer(), nullable=False),
    sa.Column('ime', sa.String(length=50), nullable=False),
    sa.Column('prezime', sa.String(length=50), nullable=False),
    sa.Column('email', sa.String(length=100), nullable=False),
    sa.Column('telefon', sa.String(length=30), nullable=True),
    sa.Column('datum_uclanjenja', sa.String(length=10), nullable=True),
    sa.PrimaryKeyConstraint('id')
    )
    op.create_table('knjige',
    sa.Column('id', sa.Integer(), nullable=False),
    sa.Column('naslov', sa.String(length=120), nullable=False),
    sa.Column('isbn', sa.String(length=20), nullable=True),
    sa.Column('godina', sa.Integer(), nullable=True),
    sa.Column('autor_id', sa.Integer(), nullable=True),
    sa.ForeignKeyConstraint(['autor_id'], ['autori.id'], ),
    sa.PrimaryKeyConstraint('id')
    )
    op.create_table('posudbe',
    sa.Column('id', sa.Integer(), nullable=False),
    sa.Column('datum_posudbe', sa.String(length=10), nullable=False),
    sa.Column('datum_vracanja', sa.String(length=10), nullable=True),
    sa.Column('aktivna', sa.Boolean(), nullable=False),
    sa.Column('knjiga_id', sa.Integer(), nullable=False),
    sa.Column('clan_id', sa.Integer(), nullable=False),
    sa.ForeignKeyConstraint(['clan_id'], ['clanovi.id'], ),
    sa.ForeignKeyConstraint(['knjiga_id'], ['knjige.id'], ),
    sa.PrimaryKeyConstraint('id')
    )


def downgrade():
    op.drop_table('posudbe')
    op.drop_table('knjige')
    op.drop_table('clanovi')
    op.drop_table('autori')

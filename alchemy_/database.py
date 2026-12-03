from sqlalchemy.orm import declarative_base, sessionmaker
from sqlalchemy import create_engine

engine = create_engine("postgresql://example:password@localhost/person", echo=True)

Base = declarative_base()

sessionLocal = sessionmaker(bind=engine)


# all this to connect with the database
from sqlmodel import SQLModel, create_engine, Session

# SQLite database file path
DATABASE_URL = "sqlite:///./ecommerce.db"

# Create database engine
engine = create_engine(DATABASE_URL, echo=True)


# Create all tables in the database
def create_db_and_tables():
    SQLModel.metadata.create_all(engine)


# Dependency to get a database session for each request
def get_session():
    with Session(engine) as session:
        yield session
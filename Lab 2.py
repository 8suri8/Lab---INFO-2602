
import typer
from typing import Optional
from sqlmodel import SQLModel, Field, create_engine, Session, select

# Database setup
engine = create_engine("sqlite:///database.db")
app = typer.Typer()

class User(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    email: str
    username: str

SQLModel.metadata.create_all(engine)

def get_session():
    return Session(engine)

@app.command()
def list_users(limit: int = 10, offset: int = 0):
    with get_session() as session:
        users = session.exec(select(User).offset(offset).limit(limit)).all()
        for u in users:
            print(f"ID: {u.id} | Email: {u.email} | Username: {u.username}")

if __name__ == "__main__":
    app()
from fastapi import Depends, FastAPI
from sqlalchemy.orm import Session, sessionmaker
from starlette.requests import Request
from pydantic import BaseModel
from db import Todo, engine

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)#セッション作成

class TodoIn(BaseModel):#APIに渡すデータの定義
    title: str
    memo: str | None = None
    deadline: str | None = None
    color: str = "blue"
    priority: int = 3

app = FastAPI()

def get_db():#データベース接続時に関数を渡す
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/todos")
def create_todo(todo: TodoIn, db: Session = Depends(get_db)):
    new_todo = Todo(
        title=todo.title,
        memo=todo.memo,
        deadline=todo.deadline,
        color=todo.color,
        priority=todo.priority,  # そのまま保存
    )
    db.add(new_todo)
    db.commit()
    db.refresh(new_todo)
    return new_todo

@app.get("/todos")
def list_todos(db: Session = Depends(get_db)):
    return db.query(Todo).order_by(Todo.priority.asc()).all()
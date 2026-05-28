from fastapi import FastAPI,Depends,HTTPException
from sqlalchemy.orm import Session
from database import engine, get_db
import models,schemas

# Yeh line DB mein table automatically banati hai
models.Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Todo App is running "}

#create
@app.post('/todos')
def create_todo(todo: schemas.TodoCreate, db: Session = Depends(get_db)):
    new_todo = models.Todo(
        title     = todo.title,
        completed = todo.completed
    )
    db.add(new_todo)      # DB mein add karo
    db.commit()           # Save karo
    db.refresh(new_todo)  # Updated data wapas lao
    return new_todo

@app.get("/todos")
def get_all_todos(db: Session = Depends(get_db)):
    todos = db.query(models.Todo).all()
    return todos


@app.get("/todos/{todo_id}")
def get_one_todo(todo_id: int, db: Session = Depends(get_db)):
    todo = db.query(models.Todo).filter(models.Todo.id == todo_id).first()
    if todo is None:
        raise HTTPException(status_code=404, detail="Todo not present")
    return todo
    

@app.put("/todos/{todo_id}")
def update_todo(todo_id: int, todo: schemas.TodoCreate, db: Session = Depends(get_db)):
    existing_todo = db.query(models.Todo).filter(models.Todo.id == todo_id).first()
    if existing_todo is None:
        raise HTTPException(status_code=404, detail="Todo not present")
    existing_todo.title     = todo.title
    existing_todo.completed = todo.completed
    db.commit()
    db.refresh(existing_todo)
    return existing_todo

@app.delete("/todos/{todo_id}")
def delete_todo(todo_id: int, db: Session = Depends(get_db)):
    todo = db.query(models.Todo).filter(models.Todo.id == todo_id).first()
    if todo is None:
        raise HTTPException(status_code=404, detail="Todo not present")
    db.delete(todo)
    db.commit()
    return {"message": "Todo deleted "}   
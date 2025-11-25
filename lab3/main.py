from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import bcrypt

app = FastAPI()

class User(BaseModel):
    username: str
    password: str

class Note(BaseModel):
    title: str
    content: str

users = {}
notes = []
next_id = 1

def hash_password(password: str) -> bytes:
    password = password[:72] #ограничение на длинну пароля
    return bcrypt.hashpw(password.encode(), bcrypt.gensalt())

def check_password(password: str, password_hash: bytes) -> bool:
    password = password[:72]
    return bcrypt.checkpw(password.encode(), password_hash)

@app.post("/users/register")
def register(user: User):
    if user.username in users:
        raise HTTPException(status_code=400, detail="Пользователь уже существует")

    password_hash = hash_password(user.password)

    users[user.username] = {
        "password_hash": password_hash
    }

    return {"message": "Успешная регистрация"}


@app.post("/users/login")
def login(user: User):
    if user.username not in users:
        raise HTTPException(status_code=400, detail="Пользователь не найден")

    stored_hash = users[user.username]["password_hash"]

    if not check_password(user.password, stored_hash):
        raise HTTPException(status_code=400, detail="Неправильный пароль")

    return {"message": "Успешная авторизация"}

@app.get("/notes")
def get_notes():
    return notes

@app.get("/notes/stats")
def notes_stats():
    return {"count": len(notes)}

@app.get("/notes/{note_id}")
def get_note(note_id: int):
    for n in notes:
        if n["id"] == note_id:
            return n
    raise HTTPException(status_code=404, detail="Заметка не найдена")

@app.post("/notes")
def add_note(note: Note):
    global next_id
    new_note = {"id": next_id, "title": note.title, "content": note.content}
    notes.append(new_note)
    next_id += 1
    return new_note

@app.put("/notes/{note_id}")
def update_note(note_id: int, note: Note):
    for n in notes:
        if n["id"] == note_id:
            n["title"] = note.title
            n["content"] = note.content
            return n
    raise HTTPException(status_code=404, detail="Заметка не найдена")

@app.delete("/notes/{note_id}")
def delete_note(note_id: int):
    for n in notes:
        if n["id"] == note_id:
            notes.remove(n)
            return {"message": "Заметка удалена"}
    raise HTTPException(status_code=404, detail="Заметка не найдена")

@app.delete("/notes")
def delete_all_notes():
    notes.clear()
    return {"message": "Все заметки удалены"}
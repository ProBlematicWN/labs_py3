from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.mount("/static", StaticFiles(directory="static"), name="static")

class NoteBase(BaseModel):
    title: str
    content: str


class Note(NoteBase):
    id: int

notes = [
    Note(id=1, title="Первая заметка", content="Содержимое первой заметки"),
    Note(id=2, title="Вторая заметка", content="Содержимое второй заметки")
]
current_id = 1

@app.get("/")
def read_root():
    return FileResponse("static/index.html")

@app.get("/notes", response_model=list[Note])
def get_notes():
    return notes

@app.get("/notes/{note_id}", response_model=Note)
def get_note(note_id: int):
    for note in notes:
        if note["id"] == note_id:
            return note
    raise HTTPException(status_code=404, detail="Заметка не найдена")

@app.get("/notes/stats")
def get_stats():
    return {"count": len(notes)}

@app.post("/notes", response_model=Note, status_code=201)
def create_note(note: NoteBase):
    global current_id

    new_note = {
        "id": current_id,
        "title": note.title,
        "content": note.content
    }

    notes.append(new_note)
    current_id += 1
    return new_note

@app.put("/notes/{note_id}", response_model=Note)
def update_note(note_id: int, new_data: NoteBase):
    for note in notes:
        if note["id"] == note_id:
            note["title"] = new_data.title
            note["content"] = new_data.content
            return note

    raise HTTPException(status_code=404, detail="Заметка не найдена")

@app.delete("/notes/{note_id}")
def delete_note(note_id: int):
    for note in notes:
        if note["id"] == note_id:
            notes.remove(note)
            return {"message": "Заметка удалена"}

    raise HTTPException(status_code=404, detail="Заметка не найдена")

@app.delete("/notes")
def delete_all_notes():
    notes.clear()
    return {"message": "Все заметки удалены"}
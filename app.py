from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

from database import SessionLocal, engine, Base
from models import Flashcard
from schemas import FlashcardRequest, FlashcardResponse

app = FastAPI()

Base.metadata.create_all(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


#READ
@app.get("/flashcards", response_model=list[FlashcardResponse])
def get_flashcards(db: Session = Depends(get_db)):
    return db.query(Flashcard).all()


#CREATE
@app.post("/flashcards", response_model=FlashcardResponse)
def create_flashcard(data: FlashcardRequest, db: Session = Depends(get_db)):
    card = Flashcard(
        question=data.question,
        answer=data.answer
    )
    db.add(card)
    db.commit()
    db.refresh(card)
    return card


#UPDATE
@app.put("/flashcards/{id}", response_model=FlashcardResponse)
def update_flashcard(id: int, data: FlashcardRequest, db: Session = Depends(get_db)):
    card = db.query(Flashcard).filter(Flashcard.id == id).first()
    if not card:
        raise HTTPException(status_code=404, detail="Flashcard not found")
    card.question = data.question
    card.answer = data.answer
    db.commit()
    db.refresh(card)
    return card


#DELETE
@app.delete("/flashcards/{id}")
def delete_flashcard(id: int, db: Session = Depends(get_db)):
    card = db.query(Flashcard).filter(Flashcard.id == id).first()
    if not card:
        raise HTTPException(status_code=404, detail="Flashcard not found")
    db.delete(card)
    db.commit()
    return {"msg": "Flashcard deleted"}

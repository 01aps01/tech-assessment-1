from pydantic import BaseModel

class FlashcardRequest(BaseModel):
    question: str
    answer: str


class FlashcardResponse(FlashcardRequest):
    id: int

    class Config:
        orm_mode = True

from pydantic import BaseModel, Field, field_validator

class Feedback(BaseModel):
    name: str = Field(..., min_length=2, max_length=50)
    message: str = Field(..., min_length=10, max_length=500)

    @field_validator("message")
    def check_forbidden_words(cls, value):
        forbidden = ["кринж", "рофл", "фу"]
        text = value.lower()

        for word in forbidden:
            if word in text:
                raise ValueError("Использование недопустимых слов")

        return value
    
class User(BaseModel):
    name: str
    id: int
    
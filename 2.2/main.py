from fastapi import FastAPI
import models

app = FastAPI()

feedbacks = []

@app.get("/users")
async def get_user():
    return user 

@app.post("/user")
async def get_dataUser(new_user: models.User):
    is_adult = new_user.age >= 18
    return {
        "name": new_user.name,
        "age": new_user.age,
        "is_adult": is_adult
    }
    
    
@app.post("/feedback")
def create_feedback(feedback: models.Feedback):
    feedbacks.append(feedback)
    return {"message": f"Спасибо, {feedback.name}! Ваш отзыв сохранён."}

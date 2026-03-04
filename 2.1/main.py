from fastapi import FastAPI
import models 

feedbackSrorage: list[models.Feedback] = []

app = FastAPI()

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
async def receive_feedback(feedback: models.Feedback):
    feedbackSrorage.append(feedback)
    return {
        "message": f"Спасибо, {feedback.name}, Ваш отзыв получен!"
    }


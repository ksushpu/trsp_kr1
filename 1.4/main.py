from fastapi import FastAPI
import models 

app = FastAPI()

user = models.User(
    name="Ксения Гриневич",  
    id=1
)


@app.get("/users")
async def get_user():
    return user  
from fastapi import FastAPI
import models
from database import engine
from routes import candidates

models.Base.metadata.create_all(bind=engine)
app = FastAPI()
app.include_router(candidates.router)
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from controller.student_controller import router
from database import Base, engine
from model.student_model import Student  # create_all-এর জন্য এই import দরকার

app = FastAPI()

# index.html যেন browser থেকে এই API-কে call করতে পারে
app.add_middleware(
    CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"]
)

Base.metadata.create_all(engine)
app.include_router(router)

@app.get("/", include_in_schema=False)
def home():
    return FileResponse("index.html")


@app.get("/script.js", include_in_schema=False)
def script():
    return FileResponse("script.js")


@app.get("/style.css", include_in_schema=False)
def style():
    return FileResponse("style.css")
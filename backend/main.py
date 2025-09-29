from fastapi import FastAPI, UploadFile, Form
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
from services.file_handler import process_pdf
from services.rag_chain import ask_question

# Load .env
load_dotenv()

app = FastAPI()

# Allow frontend access
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Change to your frontend URL in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"message": "RAG Backend Running ✅"}

@app.post("/upload")
async def upload_pdf(file: UploadFile):
    file_path = f"data/uploads/{file.filename}"
    with open(file_path, "wb") as f:
        f.write(await file.read())

    process_pdf(file_path, file.filename)
    return {"status": "success", "file": file.filename}

@app.post("/ask")
async def ask(file_name: str = Form(...), question: str = Form(...)):
    answer = ask_question(file_name, question)
    return {"answer": answer}

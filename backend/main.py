from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from rag.embedder import create_index
from rag.retriever import retrieve
from rag.llm import generate_response

app = FastAPI()

# CORS settings
origins = [
    "http://localhost:5173",  # React dev server
    "http://127.0.0.1:5173"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,  # allow only your frontend
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

with open("data/medical_docs.txt") as f:
    documents = f.read().split("\n")

index, _ = create_index(documents)

class Query(BaseModel):
    message: str

@app.post("/chat")
def chat(query: Query):
    try:
        if any(word in query.message.lower() for word in ["chest pain", "unconscious", "breathing"]):
            return {
                "response": "⚠️ This may be a medical emergency. Please contact a doctor or emergency services immediately."
            }

        context = retrieve(query.message, documents, index)

        # Debug print
        print("Context retrieved:", context)

        answer = generate_response(" ".join(context), query.message)

        disclaimer = "\n\n⚠️ This information is for educational purposes only and not a substitute for professional medical advice."
        return {"response": answer + disclaimer}

    except Exception as e:
        print("ERROR in /chat:", e)
        return {"response": f"Error: {e}"}

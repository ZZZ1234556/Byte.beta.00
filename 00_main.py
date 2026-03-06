from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pydantic import BaseModel
from openai import OpenAI
import os

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

client = OpenAI()

class Mensaje(BaseModel):
    texto: str

def responder(texto):
    respuesta = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "Eres una IA útil y profesional."},
            {"role": "user", "content": texto}
        ]
    )
    return respuesta.choices[0].message.content

@app.post("/chat")
def chat(mensaje: Mensaje):
    return {"respuesta": responder(mensaje.texto)}

@app.get("/")
def leer_index():
    return FileResponse("index.html")
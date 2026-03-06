from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

app = FastAPI()
client = OpenAI()

class Message(BaseModel):
    text: str

@app.get("/", response_class=HTMLResponse)
def home():
    return """
    <html>
        <head>
            <title>Byte IA</title>
        </head>
        <body>
            <h1>Byte IA 🤖</h1>
            <input id="message" type="text" placeholder="Escribe algo...">
            <button onclick="sendMessage()">Enviar</button>
            <p id="response"></p>

            <script>
                async function sendMessage() {
                    const text = document.getElementById("message").value;
                    
                    const response = await fetch("/chat", {
                        method: "POST",
                        headers: {
                            "Content-Type": "application/json"
                        },
                        body: JSON.stringify({ text: text })
                    });

                    const data = await response.json();
                    document.getElementById("response").innerText = data.reply;
                }
            </script>
        </body>
    </html>
    """

@app.post("/chat")
def chat(message: Message):
    response = client.responses.create(
        model="gpt-5-nano",
        input=message.text
    )

    return {"reply": response.output_text}
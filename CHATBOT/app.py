from flask import Flask, request, jsonify, render_template
from groq import Groq

app = Flask(__name__)
GROQ_API_KEY = ""

client = Groq(api_key=GROQ_API_KEY)

with open("knowledge.txt","r", encoding="utf-8") as file:
    knowledge=file.read()

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods = ['POST'])
def chat():
    user_message = request.json.get("message")

    if user_message.lower() in ["hi", "hello", "hey"]:
        return jsonify({"reply":"Hello!, How can i help you?"})
    
    completion = client.chat.completions.create(
        model = "llama-3.1-8b-instant",
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a helpful assistant. Use ONLY the knowledge provided below to answer questions. "
                    "Answer the specific question asked — give only the direct answer, nothing else. "
                    "Do NOT list all the knowledge. Do NOT repeat the question. "
                    "If the question is not covered in the knowledge, reply: 'Sorry, I don't have that information.'\n\n"
                    f"Knowledge:\n{knowledge}"
                )
            },
            {
                "role": "user",
                "content": user_message
            }
        ],
    )

    bot_reply = completion.choices[0].message.content

    return jsonify({"reply":bot_reply})

if __name__=="__main__":
    app.run(debug=True)
    


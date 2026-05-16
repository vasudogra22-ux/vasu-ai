from flask import Flask, request, jsonify, render_template
from openai import OpenAI
import datetime
import os

app = Flask(__name__)

# 🔑 API KEY yaha daal
client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
    )

# 🏥 Clinic Details (customize per client)
clinic_name = "Dr Sharma Clinic"
timing = "10 AM to 6 PM"
address = "Sector 14, Gurgaon"


# 🌐 Homepage (HTML load karega)
@app.route("/")
def home():
    return render_template("index.html")


# 🤖 Chat API
@app.route("/chat", methods=["POST"])
def chat():
    try:
        msg = request.json.get("msg")

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {
                    "role": "system",
                    "content": f"You are a receptionist of {clinic_name}. Ask patient's name, problem and phone number politely. Clinic timing is {timing} and address is {address}."
                },
                {
                    "role": "user",
                    "content": msg
                }
            ]
        )

        reply = response.choices[0].message.content

        # 💾 SAVE LEADS (IMPORTANT FOR BUSINESS)
        with open("leads.txt", "a") as f:
            f.write("\n--- NEW PATIENT ---\n")
            f.write(f"Time: {datetime.datetime.now()}\n")
            f.write(f"User: {msg}\n")
            f.write(f"Bot: {reply}\n")

        return jsonify({"reply": reply})

    except Exception as e:
        return jsonify({"reply": "Error: " + str(e)})


# 📊 Leads Dashboard
@app.route("/leads")
def leads():
    try:
        with open("leads.txt", "r") as f:
            data = f.read()
        return f"<pre>{data}</pre>"
    except:
        return "No leads yet"


# ▶️ Run server
if __name__ == "__main__":
    app.run(port=5000)

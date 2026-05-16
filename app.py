from fastapi import FastAPI
from pydantic import BaseModel
from retriever import search_assessments

app = FastAPI()


class Message(BaseModel):
    role: str
    content: str


class ChatRequest(BaseModel):
    messages: list[Message]


@app.get("/health")
def health():
    return {"status": "ok"}


def is_vague(text):

    text = text.lower()

    if len(text.split()) < 4:
        return True

    return False


@app.post("/chat")
def chat(req: ChatRequest):

    latest_message = req.messages[-1].content

    lower_message = latest_message.lower()

    off_topic_keywords = [
        "weather",
        "movie",
        "politics",
        "gdp"
    ]

    for keyword in off_topic_keywords:
        if keyword in lower_message:
            return {
                "reply": "I can only help with SHL assessment recommendations.",
                "recommendations": [],
                "end_of_conversation": False
            }

    if "difference" in lower_message or "compare" in lower_message:

        return {
            "reply": "OPQ measures personality and behavior, while GSA measures cognitive ability and problem-solving skills.",
            "recommendations": [],
            "end_of_conversation": False
        }

    if is_vague(latest_message):

        return {
            "reply": "What role are you hiring for and what skills are important?",
            "recommendations": [],
            "end_of_conversation": False
        }

    results = search_assessments(latest_message)

    recommendations = []

    for item in results:

        recommendations.append({
            "name": item["name"],
            "url": item["url"],
            "test_type": item["test_type"]
        })

    return {
        "reply": f"Here are {len(recommendations)} recommended SHL assessments.",
        "recommendations": recommendations,
        "end_of_conversation": False
    }

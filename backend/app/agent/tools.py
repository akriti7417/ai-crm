from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os
import json
from app.db.database import collection

load_dotenv()

llm = ChatGroq(
    groq_api_key=os.getenv("GROQ_API_KEY"),
    model="llama-3.1-8b-instant",   # ✅ working model
    temperature=0
)

def log_interaction_tool(message: str):
    prompt = f"""
    You are a CRM assistant for healthcare sales reps.

    Extract structured interaction details from the message.

    Return ONLY JSON with:
    - hcp_name
    - interaction_type (Call/Visit/Meeting)
    - product
    - notes
    - sentiment (Positive/Neutral/Negative)
    - follow_up (Yes/No)

    IMPORTANT RULES:
    - If product is missing, return "unknown"
    - If sentiment is unclear, return "neutral"
    - If follow_up is unclear, return "no"
    - Do NOT return null values
    - Always return valid JSON (no markdown, no backticks)

    Message:
    {message}
    """

    response = llm.invoke(prompt)

    print("RAW LLM RESPONSE:", response.content)

    try:
        # ✅ Clean markdown (```json)
        cleaned = response.content.replace("```json", "").replace("```", "").strip()

        data = json.loads(cleaned)

        # ✅ Save to MongoDB
        collection.insert_one(data)

        data["product"] = data.get("product") or "unknown"
        data["sentiment"] = data.get("sentiment") or "neutral"
        data["follow_up"] = data.get("follow_up") or "no"

        # ❗ IMPORTANT FIX: DO NOT return Mongo object
        return data   # only return clean JSON

    except Exception as e:
        return {
            "error": "Invalid JSON from LLM",
            "details": str(e),
            "raw_response": response.content
        }
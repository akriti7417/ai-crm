from fastapi import FastAPI, Query
from pydantic import BaseModel
from app.agent.graph import graph
from app.db.database import collection
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # for dev
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatRequest(BaseModel):
    message: str


# ✅ CHAT API
@app.post("/chat")
async def chat(req: ChatRequest):
    result = graph.invoke({
        "message": req.message
    })

    # ✅ Remove MongoDB ObjectId if present
    if "structured_data" in result and isinstance(result["structured_data"], dict):
        result["structured_data"].pop("_id", None)

    return result


# ✅ GET INTERACTIONS (WITH FILTER + SORT)
@app.get("/interactions")
def get_interactions(
    sentiment: str = Query(None),
    doctor: str = Query(None),
    interaction_type: str = Query(None)
):
    query = {}

    if sentiment:
        query["sentiment"] = sentiment.lower()

    if doctor:
        query["hcp_name"] = doctor

    if interaction_type:
        query["interaction_type"] = interaction_type.lower()

    data = list(
        collection.find(query, {"_id": 0})
        .sort("created_at", -1)  # latest first
    )

    return data


# ✅ STATS API (VERY IMPRESSIVE)
@app.get("/stats")
def get_stats():
    total = collection.count_documents({})

    positive = collection.count_documents({"sentiment": "positive"})
    negative = collection.count_documents({"sentiment": "negative"})
    neutral = collection.count_documents({"sentiment": "neutral"})

    return {
        "total_interactions": total,
        "positive": positive,
        "negative": negative,
        "neutral": neutral
    }
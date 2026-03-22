from pymongo import MongoClient

# ✅ Your MongoDB Atlas connection string
MONGO_URI = "mongodb+srv://shivamvermakri009ti_db_user:Je0cSH6l36SNJrns@cluster0.h0rkvbj.mongodb.net/?retryWrites=true&w=majority"

# ✅ Connect to MongoDB
client = MongoClient(MONGO_URI)

# ✅ Create database
db = client["ai_crm"]

# ✅ Create collection
collection = db["interactions"]
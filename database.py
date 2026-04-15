from pymongo import MongoClient
from datetime import datetime
from bson.objectid import ObjectId

def get_collection():
    return MongoClient("mongodb://localhost:27017/")["finance_tracker"]["transactions"]

def add_transaction(amount, category, trans_type, note=""):
    get_collection().insert_one({
        "amount": float(amount),
        "category": category,
        "type": trans_type,
        "note": note,
        "date": datetime.now().strftime("%Y-%m-%d"),
        "timestamp": datetime.now()
    })

def get_all_transactions():
    return list(get_collection().find().sort("timestamp", -1))

def delete_transaction(transaction_id):
    get_collection().delete_one({"_id": ObjectId(transaction_id)})

def get_summary():
    t = get_all_transactions()
    income = sum(x["amount"] for x in t if x["type"] == "Income")
    expense = sum(x["amount"] for x in t if x["type"] == "Expense")
    return income, expense, income - expense
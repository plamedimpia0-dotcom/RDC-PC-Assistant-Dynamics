from fastapi import FastAPI
from passlib.context import CryptContext

from db import cursor, conn
from recommender import get_laptops, recommend_laptops

app = FastAPI()

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


# ======================
# PASSWORD SECURITY
# ======================

def hash_password(password):
    return pwd_context.hash(password)

def verify_password(password, hashed):
    return pwd_context.verify(password, hashed)


# ======================
# HOME
# ======================

@app.get("/")
def home():
    return {"status": "API OK"}


# ======================
# REGISTER
# ======================

@app.post("/register")
def register(username: str, password: str):

    hashed = hash_password(password)

    try:
        cursor.execute("""
            INSERT INTO users (username, password, plan)
            VALUES (?, ?, 'free')
        """, (username, hashed))

        conn.commit()

        return {"message": "User created", "plan": "free"}

    except:
        return {"error": "User already exists"}


# ======================
# LOGIN
# ======================

@app.post("/login")
def login(username: str, password: str):

    cursor.execute("SELECT password, plan FROM users WHERE username=?", (username,))
    user = cursor.fetchone()

    if not user:
        return {"error": "User not found"}

    hashed, plan = user

    if not verify_password(password, hashed):
        return {"error": "Wrong password"}

    return {
        "message": "Login success",
        "username": username,
        "plan": plan
    }


# ======================
# RECOMMENDATION ENGINE
# ======================

@app.get("/recommend")
def recommend(username: str, budget: int, usage: str):

    cursor.execute("SELECT plan FROM users WHERE username=?", (username,))
    user = cursor.fetchone()

    if not user:
        return {"error": "User not found"}

    plan = user[0]

    laptops = get_laptops()
    results = recommend_laptops(laptops, budget, usage)

    # limitation free plan
    if plan == "free":
        results = results[:2]

    return {
        "plan": plan,
        "results": results
    }
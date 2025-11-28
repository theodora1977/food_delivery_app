import random
from fastapi import FastAPI, Body
from pydantic import BaseModel, EmailStr, Field
from typing import List
from schema import (
    UserSignup,
    UserLogin,
    OtpRequest,
    EmailVerification,
    CategoryCreate,
    FoodItemCreate,
    RestaurantCreate,
    OrderCreate
)

from db_utils import (
    save_user,
    save_otp,
    save_category,
    save_food_item,
    save_order,
    save_restaurant,
    find_user_by_email,
    find_otp
)

app = FastAPI(
    title="Food Delivery API",
    description="Food Delivery Backend",
    version="1.0.0"
)

# ------------------ HOME ------------------ #
@app.get("/")
def home():
    return {"message": "API is running"}


# ------------------ SIGNUP ------------------ #
@app.post("/signup")
def signup_user(user: UserSignup):
    try:
        result = save_user(user.dict())
        return result
    except Exception:
        return {"success": False, "message": "Signup failed"}


# ------------------ SEND OTP ------------------ #
@app.post("/send-otp")
def send_otp(req: OtpRequest):
    try:
        user = find_user_by_email(req.email)
        if not user:
            return {"success": False, "message": "User not found"}

        code = str(random.randint(100000, 999999))
        otp_data = {"user_id": user.get("id"), "code": code}
        save_otp(otp_data)

        return {"success": True, "otp": code}
    except Exception:
        return {"success": False, "message": "Failed to send OTP"}


# ------------------ VERIFY EMAIL ------------------ #
@app.post("/verify-email")
def verify_email(req: EmailVerification):
    try:
        user = find_user_by_email(req.email)
        if not user:
            return {"success": False, "message": "User not found"}

        if find_otp(user.get("id"), req.code):
            return {"success": True, "message": "Email verified"}
        return {"success": False, "message": "Invalid OTP"}
    except Exception:
        return {"success": False, "message": "Verification failed"}


# ------------------ LOGIN ------------------ #
@app.post("/login")
def login_user(req: UserLogin):
    try:
        user = find_user_by_email(req.email)
        if user and user.get("password") == req.password:
            return {"success": True, "message": "Login successful", "user": user}

        return {"success": False, "message": "User not found"}
    except Exception:
        return {"success": False, "message": "Login failed"}


# ------------------ CATEGORY ------------------ #
@app.post("/category")
def add_category(category: CategoryCreate):
    try:
        save_category(category.name)
        return {"success": True, "message": "Category added"}
    except Exception:
        return {"success": False, "message": "Failed to add category"}


# ------------------ FOOD ITEM ------------------ #
@app.post("/food")
def add_food_item(food_item: FoodItemCreate):
    try:
        save_food_item(food_item.dict())
        return {"success": True, "message": "Food item added"}
    except Exception:
        return {"success": False, "message": "Failed to add food item"}


# ------------------ RESTAURANT ------------------ #
@app.post("/restaurant")
def add_restaurant(restaurant: RestaurantCreate):
    try:
        save_restaurant(restaurant.dict())
        return {"success": True, "message": "Restaurant added"}
    except Exception:
        return {"success": False, "message": "Failed to add restaurant"}


# ------------------ ORDER ------------------ #
@app.post("/order")
def create_order(order: OrderCreate):
    try:
        save_order(order.dict())
        return {"success": True, "message": "Order created"}
    except Exception:
        return {"success": False, "message": "Failed to create order"}

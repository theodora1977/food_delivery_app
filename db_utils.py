import json
from pathlib import Path
import uuid

db_path = Path("db.json")

# ------------------ UTILITIES ------------------ #
def load_db():
    """Loads the database, ensuring all top-level keys exist."""
    if not db_path.exists():
        # If the file doesn't exist, create it with the base structure
        base_structure = {
            "users": [], "restaurants": [], "categories": [],
            "food_items": [], "orders": [], "otps": []
        }
        save_db(base_structure)
        return base_structure

    with open(db_path, "r") as f:
        data = json.load(f)
    
    # Ensure all keys are present for robustness
    for key in ["users", "restaurants", "categories", "food_items", "orders", "otps"]:
        data.setdefault(key, [])
        
    return data

def save_db(data):
    with open(db_path, "w") as f:
        json.dump(data, f, indent=4)

# ------------------ USERS ------------------ #
def find_user_by_email(email: str):
    data = load_db()
    for user in data["users"]:
        if user.get("email") == email:
            return user
    return None

def save_user(user: dict):
    data = load_db()

    # Check if email exists
    if find_user_by_email(user.get("email")):
        return {"success": False, "message": "Email already exists"}

    # Assign a unique ID to the user
    user['id'] = str(uuid.uuid4())
    data["users"].append(user)
    save_db(data)
    return {"success": True, "message": "User saved", "user": user}

# ------------------ OTP ------------------ #
def save_otp(otp: dict):
    data = load_db()
    data["otps"].append(otp)
    save_db(data)
    return {"success": True, "message": "OTP saved", "otp": otp}

def find_otp(user_id: str, code: str):
    data = load_db()
    for otp in data["otps"]:
        if otp.get("user_id") == user_id and otp.get("code") == code:
            return otp
    return None

# ------------------ CATEGORY ------------------ #
def save_category(category_name: str):
    data = load_db()
    data["categories"].append(category_name)
    save_db(data)
    return {"success": True, "message": "Category saved", "category": category_name}

# ------------------ FOOD ITEM ------------------ #
def save_food_item(food_item: dict):
    data = load_db()
    data["food_items"].append(food_item)
    save_db(data)
    return {"success": True, "message": "Food item saved", "food_item": food_item}

# ------------------ RESTAURANT ------------------ #
def save_restaurant(restaurant: dict):
    data = load_db()
    data["restaurants"].append(restaurant)
    save_db(data)
    return {"success": True, "message": "Restaurant saved", "restaurant": restaurant}

# ------------------ ORDER ------------------ #
def save_order(order: dict):
    data = load_db()
    data["orders"].append(order)
    save_db(data)
    return {"success": True, "message": "Order saved", "order": order}

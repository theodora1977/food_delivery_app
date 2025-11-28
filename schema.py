# --- Pydantic Models for Request Bodies --- #

class UserSignup(BaseModel):
    name: str
    email: EmailStr
    password: str

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class OtpRequest(BaseModel):
    email: EmailStr

class EmailVerification(BaseModel):
    email: EmailStr
    code: str

class CategoryCreate(BaseModel):
    name: str

class FoodItemCreate(BaseModel):
    name: str
    description: str
    price: float
    category: str
    image_url: str
    restaurant_id: str

class RestaurantCreate(BaseModel):
    name: str
    address: str
    phone: str
    image_url: str
    rating: float

class OrderItem(BaseModel):
    food_id: str
    quantity: int

class OrderCreate(BaseModel):
    user_id: str
    restaurant_id: str
    items: List[OrderItem]
    total_amount: float
    status: str
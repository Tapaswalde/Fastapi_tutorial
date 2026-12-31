from fastapi import FastAPI,Depends,HTTPException,Request,Response, status
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from . import models,schemas,security
from .database import engine,get_db

# Creates the 'users' table in PostgreSQL automatically on startup
models.Base.metadata.create_all(bind=engine)

app = FastAPI()

# Crucial for cookies 
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://127.0.0.1:5500", "http://localhost:5500"], 
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

@app.post("/register",response_model=schemas.UserOut)
def register(user: schemas.UserCreate, db:Session = Depends(get_db)):
    existing_user = db.query(models.User).filter(models.User.email==user.email).first()
    if existing_user:
        raise HTTPException(status_code=400,detail="Email already registered")

    new_user = models.User(
        email=user.email,
        hashed_password=security.hash_password(user.password)
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

@app.post("/login")
def login(user: schemas.UserCreate,response: Response,db: Session=Depends(get_db)):
    db_user = db.query(models.User).filter(models.User.email == user.email).first()
    if not db_user or not db_user.hashed_password or not security.verify_password(user.password, db_user.hashed_password):
        raise HTTPException(status_code=401,detail="Invalid credentials")

    access_token = security.create_access_token(data={"sub":db_user.email})

    # set the jwt inside httponly cookie
    response.set_cookie(
        key="access_token",
        value=access_token,
        httponly=True,   # Blocks JS access (XSS protection)
        samesite="lax",   # CSRF protection while allowing normal navigation
        secure=False,   #set to true in production
        max_age=1800  #30 minutes in seconds
    )

    return {"message": "Logged in successfully"}

# Dependency to protect routes by reading the cookie
def get_current_user(request: Request,db: Session = Depends(get_db)):
    token = request.cookies.get("access_token")

    if not token:
        raise HTTPException(status_code=401,detail="Not authenticated")

    email = security.decode_access_token(token)
    if not email:
        raise HTTPException(status_code=401, detail="Invalid or expired token")

    user = db.query(models.User).filter(models.User.email == email).first()
    if not user:
        raise HTTPException(status_code=401, detail="User not found")

    return user

@app.get("/me",response_model=schemas.UserOut)
def read_users_me(current_user: models.User=Depends(get_current_user)):
    return current_user

@app.post("/logout")
def logout(response: Response):
    response.delete_cookie("access_token")
    return {"message": "Logged out"}
    

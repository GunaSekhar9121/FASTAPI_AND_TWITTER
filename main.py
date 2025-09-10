from fastapi import FastAPI, Depends, status, HTTPException
from pydantic import BaseModel
from typing import List, Optional
from sqlalchemy.orm import Session

import models
from database import engine, SessionLocal

app = FastAPI()
models.Base.metadata.create_all(bind=engine)

class UserCreate(BaseModel):
    username: str

class UserUpdate(BaseModel):
    username: Optional[str] = None

class UserOut(BaseModel):
    id: int
    username: str
    class Config:
        from_attributes = True  # (Pydantic v2)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/")
def root():
    return {"ok": True}

@app.post("/users", response_model=UserOut, status_code=status.HTTP_201_CREATED)
def create_user(payload: UserCreate, db: Session = Depends(get_db)):
    # prevent duplicates
    if db.query(models.User).filter(models.User.username == payload.username).first():
        raise HTTPException(status_code=409, detail="Username already exists")
    user = models.User(**payload.model_dump())
    db.add(user)
    db.commit()
    db.refresh(user)
    return user

# -------- READ (list) --------
@app.get("/users", response_model=List[UserOut])
def list_users(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return db.query(models.User).offset(skip).limit(limit).all()

# -------- READ (one) --------
@app.get("/users/{user_id}", response_model=UserOut)
def read_user(user_id: int, db: Session = Depends(get_db)):
    user = db.get(models.User, user_id)  # SQLAlchemy 1.4+/2.0 style
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

# -------- UPDATE (PUT: replace) --------
@app.put("/users/{user_id}", response_model=UserOut)
def replace_user(user_id: int, payload: UserCreate, db: Session = Depends(get_db)):
    user = db.get(models.User, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    # check duplicate username (excluding current user)
    if db.query(models.User).filter(
        models.User.username == payload.username,
        models.User.id != user_id
    ).first():
        raise HTTPException(status_code=409, detail="Username already exists")
    user.username = payload.username
    db.commit()
    db.refresh(user)
    return user

# -------- UPDATE (PATCH: partial) --------
@app.patch("/users/{user_id}", response_model=UserOut)
def update_user(user_id: int, payload: UserUpdate, db: Session = Depends(get_db)):
    user = db.get(models.User, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    data = payload.model_dump(exclude_unset=True)
    if "username" in data:
        new_name = data["username"]
        if new_name and db.query(models.User).filter(
            models.User.username == new_name,
            models.User.id != user_id
        ).first():
            raise HTTPException(status_code=409, detail="Username already exists")
        user.username = new_name
    db.commit()
    db.refresh(user)
    return user

# -------- DELETE --------
@app.delete("/users/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_user(user_id: int, db: Session = Depends(get_db)):
    user = db.get(models.User, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    db.delete(user)
    db.commit()
    return None

from sqlalchemy.orm import Session
from model.user_table import User
from schemas.user_validation import UserCreate
from auth.auth_handler import hash_password, verify_password, create_token
from fastapi import HTTPException


# register new user
def register_user(db: Session, data: UserCreate):

    # Email exist?
    existing = db.query(User).filter(User.email == data.email).first()
    if existing:
        raise HTTPException(
            status_code=400,
            detail="email exist"
        )

    # Hashing Password 
    hashed = hash_password(data.password)

    # create user
    new_user = User(
        name     = data.name,
        email    = data.email,
        password = hashed,      # Hash store 
        role     = data.role
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user


# Login 
def login_user(db: Session, data):

    #  Find Email 
    user = db.query(User).filter(User.email == data.email).first()
    if not user:
        raise HTTPException(
            status_code=404,
            detail="Email is not registered"
        )

    # Check Password
    if not verify_password(data.password, user.password):
        raise HTTPException(
            status_code=401,
            detail="Password galat hai"
        )

    # Create Token
    token = create_token({
        "id"   : user.id,
        "email": user.email,
        "role" : user.role
    })

    return {"access_token": token, "token_type": "bearer"}
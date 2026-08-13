from fastapi import FastAPI,Depends,status,HTTPException
from database import Base,engine,get_db
from sqlalchemy.orm import Session
import Models
import schema
import access_token
import authe_pass
app = FastAPI()
Base.metadata.create_all(bind=engine)
@app.post("/auth/register",status_code=status.HTTP_201_CREATED)
def register(data: schema.RegisterRequest,db: Session = Depends(get_db)):
    existing_user = db.query(Models.UserModel).filter(
        Models.UserModel.email == data.email
    ).first()
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email đã được sử dụng"
        )
    if len(data.password) < 8: 
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Mật khẩu phải có ít nhất 8 ký tự"
        )
    if not any(char.isupper() for char in data.password):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Mật khẩu phải có ít nhất một chữ hoa"
        )
    if not any(char.isdigit() for char in data.password):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Mật khẩu phải có ít nhất một chữ số"
        )
    password_hash = authe_pass.hash_password(data.password)
    new_user = Models.UserModel(
        email=data.email,
        password_hash=password_hash,
        full_name=data.full_name,
        role="student",
        is_active=True
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return {
        "message": "Đăng ký tài khoản thành công",
        "data": new_user
    }
@app.post("/auth/login")
def login(data: schema.LoginRequest,db: Session = Depends(get_db)):
    user = db.query(Models.UserModel).filter(Models.UserModel.email == data.email).first()
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Email hoặc mật khẩu không chính xác"
        )
    if not user.is_active:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Tài khoản đã bị khóa"
        )
    if not authe_pass.verify_password(
        data.password,
        user.password_hash
    ):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Email hoặc mật khẩu không chính xác"
        )
    access_token = access_token.create_access_token(user.id)
    return {
        "access_token": access_token,
        "token_type": "bearer",
        "expires_in": 1800
    }
@app.get("/auth/me")
def get_me(current_user: Models.UserModel):
    return current_user
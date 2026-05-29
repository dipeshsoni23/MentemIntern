from jose import jwt
from datetime import datetime,timedelta
from passlib.context import CryptContext



#password hashing tool
pwd_context= CryptContext(schemes=["bcrypt"])

Secret_key="iaskldjljil1233ggdf"
Algorithm="HS256"    #way to create token
Expire_min=10

#password hashing
def hash_password(password:str):
    return pwd_context.hash(password)

#check password when login
def verify_password(plain_password, hash_password):
    return pwd_context.verify(plain_password,hash_password)

#create Token
def create_token(data:dict):
    to_encode=data.copy()
    
    #expire time of token
    expire=datetime.now() + timedelta(minutes=Expire_min)
    to_encode.update({"exp":expire})
    
    #create token
    token=jwt.encode(to_encode,Secret_key,algorithm=Algorithm)
    return token

#Token verify
def verify_token(token: str):
    try:
        payload = jwt.decode(token,Secret_key,algorithms=[Algorithm])
        return payload
    except:
        return None

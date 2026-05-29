from fastapi import FastAPI
from fastapi.security import HTTPBearer 
from database.db import Base, engine
from routers.risk_endpoints import router as risk_router
from routers.user_endpoints import router as user_router
from routers.comment_endpoints import router as comment_router
from routers.dashboard_endpoints import router as dashboard_router
#create tables in DB
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Risk Management System")
security = HTTPBearer()

#join router
app.include_router(risk_router)
app.include_router(user_router)
app.include_router(comment_router)
app.include_router(dashboard_router)

@app.get("/")
def root():
    return {"message": "Risk Management API Is Running!"}
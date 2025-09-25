# routers/config.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from models import ServiceConfig
from database import SessionLocal

router = APIRouter()

# DBセッション取得
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# サービス名と環境でサービスごとの情報を取得するAPI
@router.get("/{service}/{env}")
def get_config(service: str, env: str, db: Session = Depends(get_db)):
    # DBからデータ取得
    rows = db.query(ServiceConfig).filter(
        ServiceConfig.service == service,
        ServiceConfig.environment == env
    ).all()
    
    if not rows:
        raise HTTPException(status_code=404, detail="Config not found")
    
    return {
        "service": service,
        "environment": env,
        "config": {row.key: row.value for row in rows}
    }

from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from sqlalchemy import text
from database import Base, engine, get_db

Base.metadata.create_all(bind = engine)

app = FastAPI(title="Mối quan hệ bảng")

@app.get("/test")
def get_connect_db(db: Session = Depends(get_db)):
    db.execute(text("SELECT 1"))
    return {
        "message": "Thành công"
    }

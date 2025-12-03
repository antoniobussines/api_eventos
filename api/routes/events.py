from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from api.database import SessionLocal
from models.event import Evento
from celery.result import AsyncResult
from worker.celery_app import celery_app
from api.auth_utils import get_current_admin

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/eventos")
def listar_eventos(db: Session = Depends(get_db), admin: dict = Depends(get_current_admin)):
    return db.query(Evento).all()


@router.get("/eventos/reporte/{reporte_id}")
def obtener_resultado_del_reporte(reporte_id: str, admin: dict = Depends(get_current_admin)): 
    resultado = AsyncResult(reporte_id, app=celery_app)
    return {
        "status": resultado.status,
        "result": resultado.result
    }

from fastapi import FastAPI, HTTPException
from worker.tasks import process_event
from api.routes import events, exportacion, auth
from api.database import SessionLocal, engine, Base
from models.event import Evento
from api.shemas.event import EventoCreate
from api.auth_utils import get_current_admin, Depends

Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.post("/event")
def recibir_evento(event: dict):
    nombre = event.get("nombre")
    result = process_event.delay(nombre)
    return {"task_id": result.id, "status": "procesando"}

@app.put("/event/{event_id}")
def actualizar_evento(event_id: int, datos: dict):
    db = SessionLocal()
    evento = db.query(Evento).filter(Evento.id == event_id).first()
    if not evento:
        raise HTTPException(status_code=404, detail="Evento no encontrado")

    db.commit()
    db.refresh(evento)
    return {"id": evento.id, "nombre": evento.nombre, "estado": "completado"}

app.include_router(events.router)
app.include_router(exportacion.router_exportaciones)
app.include_router(auth.router_auth)

@app.delete("/event/{event_id}")
def eliminar_evento(event_id: int):
    db = SessionLocal()
    evento = db.query(Evento).filter(Evento.id == event_id).first()
    if not evento:
        raise HTTPException(status_code=404, detail="Evento no encontrado")

    db.delete(evento)
    db.commit()
    return {"estado": f"evento eliminado {event_id} correctamente"}




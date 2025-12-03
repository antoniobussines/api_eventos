from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from api.database import SessionLocal 
from api.auth_utils import create_access_token, verify_password, get_password_hash
from worker.tasks import creacion_de_usuario
from api.shemas.event import UserTable
from models.event import Usuario

router_auth = APIRouter(prefix="/auth", tags=["Auth"])

@router_auth.post("/crearUser")
def crear_usuario(datos : UserTable ):
    resultado = creacion_de_usuario.delay(datos.nombre, datos.contrasena, datos.rol)  
    return {"estado": "tarea enviada", "task_id": resultado.id}

@router_auth.post("/login")
def login(form_data: OAuth2PasswordRequestForm = Depends()):
    db: Session = SessionLocal()  

    try:
        user = db.query(Usuario).filter(Usuario.nombre == form_data.username).first()
        if not user or not verify_password(form_data.password, user.password):
            raise HTTPException(status_code=400, detail="Usuario o contraseña incorrectos")

        token = create_access_token({"sub": user.nombre, "rol": user.rol})
        return {"access_token": token, "token_type": "bearer"}
    finally:
        db.close() 
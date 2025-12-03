from fastapi import APIRouter, Depends
from api.auth_utils import decode_token, oauth2_scheme
from worker.tasks import exportacion_datos

router_exportaciones = APIRouter(prefix="/exportaciones", tags=["Exportaciones"])

@router_exportaciones.post("/{tipo}" )
def generar_exportacion(tipo: str, token: str = Depends(oauth2_scheme)):
    user = decode_token(token)  
    result = exportacion_datos.delay(tipo)
    return {"task_id": result.id, "estado": "exportando", "tipo": tipo, "usuario": user["sub"]} 

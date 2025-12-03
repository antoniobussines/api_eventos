from .celery_app import celery_app
from api.database import SessionLocal
from models.event import Evento, Usuario
from fpdf import FPDF
from api.auth_utils import get_password_hash
import datetime
import pandas as pd


@celery_app.task(name="worker.task.creacion_de_usuario")
def creacion_de_usuario(nombre: str, contraseña: str, rol: str):
    db = SessionLocal()

    comprobante = db.query(Usuario).filter(Usuario.nombre == nombre).first()
    if comprobante:
        return {"resultado": f"el nombre {nombre} ya está ocupado"}

    hashed_password = get_password_hash(contraseña)  
    usuario = Usuario(nombre=nombre, password=hashed_password, rol=rol)
    db.add(usuario)
    db.commit()
    db.refresh(usuario)

    return {"resultado": f"usuario registrado correctamente {usuario.nombre}"}

@celery_app.task(name="worker.tasks.process_event")
def process_event(nombre: str):
    db = SessionLocal()
    nuevo_evento = Evento(nombre=nombre, estado="procesado")
    db.add(nuevo_evento)
    db.commit()
    print(f"Evento guardado en DB: {nombre}")
    return {"resultado": f"Evento {nombre} procesado"}


@celery_app.task(name="worker.tasks.exportacion_datos")
def exportacion_datos(tipo: str):
    db = SessionLocal()
    datos = db.query(Evento).all()

    lista_datos = [{"id": e.id, "nombre": e.nombre, "estado": e.estado} for e in datos]
    df = pd.DataFrame(lista_datos)

    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")

    if tipo == "csv":
        ruta = f"/app/export_datos_{timestamp}.csv"
        df.to_csv(ruta, index=False)

    elif tipo == "pdf":
        ruta = f"/app/export_datos_{timestamp}.pdf"
        pdf = FPDF()
        pdf.add_page()
        pdf.set_font("Arial", size=12)
        for row in lista_datos:
            pdf.cell(200, 10, txt=str(row), ln=True)
        pdf.output(ruta)

    else:  
        ruta = f"/app/export_datos_{timestamp}.xlsx"
        df.to_excel(ruta, index=False)

    print(f"Datos exportados en {ruta}")
    return {"resultado": f"Exportación correcta: los datos han sido exportados en {ruta}"}



   




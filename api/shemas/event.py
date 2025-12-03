from pydantic import BaseModel 
from typing import List

class EventoCreate(BaseModel):
    nombre: str
    estado: str

class EventoUpdate(BaseModel):
    estado: str

class Eventos_create(BaseModel):

    eventos : List[EventoCreate]


class UserTable(BaseModel):

    nombre : str
    contrasena :str
    rol :str
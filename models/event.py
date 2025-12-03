from sqlalchemy import Column, Integer, String
from api.database import Base

class Evento(Base):
    __tablename__ = "eventos"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String, index=True)
    estado = Column(String, default="pendiente")


class Usuario(Base):

    __tablename__ ="usuarios"

    id = Column(Integer, primary_key=True, index=True)
    nombre =Column(String, index = True, unique=True)
    password = Column(String, nullable=False)
    rol = Column(String, nullable=False, default= "user")
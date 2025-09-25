from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import declarative_base

Base = declarative_base()

class ServiceConfig(Base):
    __tablename__ = "service_configs"

    id = Column(Integer, primary_key=True, index=True)
    service = Column(String, index=True)
    environment = Column(String, index=True)
    key = Column(String)
    value = Column(String)

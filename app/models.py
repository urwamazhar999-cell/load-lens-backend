
from sqlalchemy import Column, Integer, String, Float
from app.database import Base


class Server(Base):
    __tablename__ = "servers"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    ip_address = Column(String(45), nullable=False)
    port = Column(Integer, default=80)
    status = Column(String(20), default="online")
    cpu_usage = Column(Float, default=0)
    memory_usage = Column(Float, default=0)
    active_connections = Column(Integer, default=0)

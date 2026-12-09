
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel, ConfigDict

from app.database import engine, Base, get_db
from app.models import Server
from app.algorithms.round_robin import round_robin_balancer
from app.algorithms.least_connections import least_connections_balancer
from app.algorithms.weighted_round_robin import weighted_balancer
from app.algorithms.random import random_balancer
app = FastAPI(
    title="LOAD LENS",
    description="Cloud-Based Load Balancer Dashboard",
    version="1.0.0"
)

# Create database tables
Base.metadata.create_all(bind=engine)


class ServerCreate(BaseModel):
    name: str
    ip_address: str
    port: int = 80


class ServerResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    ip_address: str
    port: int
    status: str
    cpu_usage: float
    memory_usage: float
    active_connections: int


@app.get("/")
def home():
    return {
        "project": "LOAD LENS",
        "message": "Backend connected!",
        "tagline": "Simulate. Compare. Optimize."
    }


@app.get("/health")
def health():
    return {"status": "online"}


# Add a new server
@app.post("/servers", response_model=ServerResponse)
def add_server(
    server: ServerCreate,
    db: Session = Depends(get_db)
):
    new_server = Server(**server.model_dump())

    db.add(new_server)
    db.commit()
    db.refresh(new_server)

    return new_server


# View all servers
@app.get("/servers", response_model=list[ServerResponse])
def get_servers(db: Session = Depends(get_db)):
    return db.query(Server).all()


# View one server
@app.get("/servers/{server_id}", response_model=ServerResponse)
def get_server(server_id: int, db: Session = Depends(get_db)):
    server = db.query(Server).filter(
        Server.id == server_id
    ).first()

    if not server:
        raise HTTPException(status_code=404, detail="Server not found")

    return server


# Delete a server
@app.delete("/servers/{server_id}")
def delete_server(server_id: int, db: Session = Depends(get_db)):
    server = db.query(Server).filter(
        Server.id == server_id
    ).first()

    if not server:
        raise HTTPException(status_code=404, detail="Server not found")

    db.delete(server)
    db.commit()

    return {"message": "Server deleted successfully"}
# Get next server using algorithm
@app.get("/next-server")
def next_server(algorithm: str = "round_robin", db: Session = Depends(get_db)):
    servers = db.query(Server).all()

    if algorithm == "round_robin":
        server = round_robin_balancer.get_next_server(servers)
    elif algorithm == "least_connections":
        server = least_connections_balancer.get_next_server(servers)
    elif algorithm == "weighted_round_robin":
        server = weighted_balancer.get_next_server(servers)
    elif algorithm == "random":
        server = random_balancer.get_next_server(servers)
    else:
        raise HTTPException(status_code=400, detail="Invalid algorithm")

    if not server:
        raise HTTPException(status_code=404, detail="No online server found")

    return {"algorithm": algorithm, "selected_server": server}
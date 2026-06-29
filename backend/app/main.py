from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from sqlalchemy.orm import Session
import httpx

from .database import Base, engine, get_db
from .models import Collection
from .schemas import CollectionCreate
from .history_model import History

app = FastAPI()

Base.metadata.create_all(bind=engine)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class RequestData(BaseModel):
    method: str
    url: str
    headers: dict = {}
    body: str = ""


@app.get("/")
def home():
    return {"message": "Backend Running"}


@app.post("/send")
async def send_request(
    data: RequestData,
    db: Session = Depends(get_db),
):
    async with httpx.AsyncClient() as client:
        response = await client.request(
            method=data.method,
            url=data.url,
            headers=data.headers,
            content=data.body,
        )

    history = History(
        method=data.method,
        url=data.url,
        status=response.status_code,
    )

    db.add(history)
    db.commit()

    return {
        "status": response.status_code,
        "headers": dict(response.headers),
        "body": response.text,
    }


# -----------------------------
# Collections
# -----------------------------

@app.post("/collections")
def save_collection(
    collection: CollectionCreate,
    db: Session = Depends(get_db),
):
    new_collection = Collection(
        name=collection.name,
        method=collection.method,
        url=collection.url,
        headers=collection.headers,
        body=collection.body,
    )

    db.add(new_collection)
    db.commit()
    db.refresh(new_collection)

    return new_collection


@app.get("/collections")
def get_collections(
    db: Session = Depends(get_db),
):
    return db.query(Collection).all()


@app.delete("/collections/{collection_id}")
def delete_collection(
    collection_id: int,
    db: Session = Depends(get_db),
):
    collection = (
        db.query(Collection)
        .filter(Collection.id == collection_id)
        .first()
    )

    if not collection:
        return {"message": "Collection not found"}

    db.delete(collection)
    db.commit()

    return {"message": "Collection deleted"}


# -----------------------------
# History
# -----------------------------

@app.get("/history")
def get_history(
    db: Session = Depends(get_db),
):
    return (
        db.query(History)
        .order_by(History.id.desc())
        .all()
    )
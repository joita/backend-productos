from fastapi import FastAPI
from .database import engine, Base
from .routers import productos
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="Fast API Back",
    description="Back en FastAPI",
    version="1.0.0",
)

origins = [
    "http://localhost:5173",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
async def startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

app.include_router(productos.router)

@app.get("/")
async def root():
    return {"message": "API de productos On"}

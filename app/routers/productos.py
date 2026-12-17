from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List
from .. import crud, schemas
from ..database import get_db


router = APIRouter(prefix="/productos", tags=["Productos"])

@router.get("/", response_model=List[schemas.ProductoResponse])
async def listar_producto(skip: int = 0, limit: int = 100, db: AsyncSession = Depends(get_db)):
    return await crud.get_all(db, skip=skip, limit=limit)


@router.get("/{producto_id}", response_model=schemas.ProductoResponse)
async def obtener_producto(producto_id: int, db: AsyncSession = Depends(get_db)):
    producto = crud.get_producto(db, producto_id)
    if not producto:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    return producto


@router.post("/", response_model=schemas.ProductoResponse, status_code=status.HTTP_201_CREATED)
async def crear_producto(producto: schemas.ProductoCreate, db: AsyncSession = Depends(get_db)):
    return await crud.create_producto(db, producto)


@router.put("/{producto_id}", response_model=schemas.ProductoResponse)
async def actualizar_producto(producto_id: int, Name: schemas.ProductoUpdate, db: AsyncSession = Depends(get_db)):
    data = await crud.update_producto(db, producto_id, Name)
    if not data:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    return data


@router.delete("/{producto_id}", response_model=schemas.ProductoResponse)
async def eliminar_producto(producto_id: int, db: AsyncSession = Depends(get_db)):
    db = await crud.delete_producto(db, producto_id)
    if not db:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    return db

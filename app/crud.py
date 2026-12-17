from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from . import models, schemas


async def get_producto(db: AsyncSession, id: int):
    result = await db.execute(
        select(models.Productos).
        where(models.Productos.id == id)
    )
    return result.scalar_one_or_none()


async def get_all(db: AsyncSession, skip: int = 0, limit: int = 100):
    result = await db.execute(
        select(models.Productos).
        offset(skip).
        limit(limit)
    )
    return result.scalars().all()


async def create_producto(db: AsyncSession, producto: schemas.ProductoCreate):
    db_productos = models.Productos(**producto.model_dump())
    db.add(db_productos)
    await db.commit()
    await db.refresh(db_productos)
    return db_productos


async def update_producto(db: AsyncSession, id: int, producto: schemas.ProductoUpdate):
    db_data = await get_producto(db, id)
    if not db_data:
        return None
    update_data = producto.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_data, key, value)
    await db.commit()
    await db.refresh(db_data)
    return db_data


async def delete_producto(db: AsyncSession, id: int):
    db_data = await get_producto(db, id)
    if not db_data:
        return None

    await db.delete(db_data)
    await db.commit()
    return db_data

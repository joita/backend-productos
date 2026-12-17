from pydantic import BaseModel, Field
from typing import Optional


class ProductoBase(BaseModel):
    name: str = Field(..., max_length=50, description="Nombre")
    description: Optional[str] = Field(None, max_length=150, description="Descripcion Producto")
    status: int = Field(1, ge=0, le=1, description="Estatus default 1")


class ProductoCreate(ProductoBase):
    pass


class ProductoUpdate(BaseModel):
    name: Optional[str] = Field(None, max_length=50)
    description: Optional[str] = Field(None, max_length=150)
    status: Optional[int] = Field(None, ge=0, le=1)


class ProductoResponse(ProductoBase):
    id: int
    
    class Config:
        from_attributes = True

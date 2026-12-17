from sqlalchemy import String, SmallInteger
from sqlalchemy.orm import Mapped, mapped_column
from .database import Base


class Productos(Base):
    __tablename__ = "Productos"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(50), nullable=False)
    description: Mapped[str] = mapped_column(String(150), nullable=True)
    status: Mapped[int] = mapped_column(SmallInteger, default=1)

from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship
from gms.app.models.base import Base, TimestampMixin

class Role(Base, TimestampMixin):
    __tablename__ ="roles"
    
    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    role_name
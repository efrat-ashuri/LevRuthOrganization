from database import Base
from sqlalchemy import Column, Integer, String, Float

class Package(Base):
    __tablename__ = "packages"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    description = Column(String)
    image_url = Column(String, nullable=False)  # URL של התמונה

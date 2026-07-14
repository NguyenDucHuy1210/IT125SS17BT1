from sqlalchemy import Column, Integer, String, Float, ForeignKey, Table
from sqlalchemy.orm import declarative_base, relationship

Base = declarative_base()

package_truck = Table(
    "package_truck",
    Base.metadata,
    Column("package_id", Integer, ForeignKey("packages.id", ondelete="CASCADE"), primary_key=True),
    Column("truck_id", Integer, ForeignKey("trucks.id", ondelete="CASCADE"), primary_key=True)
)

class Warehouse(Base):
    __tablename__ = "warehouses"

    id = Column(Integer, primary_key=True, index=True)
    warehouse_name = Column(String(255), nullable=False)
    location = Column(String(255), nullable=False)

    packages = relationship(
        "Package", 
        back_populates="warehouse"
    )

class Package(Base):
    __tablename__ = "packages"

    id = Column(Integer, primary_key=True, index=True)
    package_code = Column(String(100), unique=True, nullable=False, index=True)
    weight = Column(Float, nullable=False)
    
    warehouse_id = Column(Integer, ForeignKey("warehouses.id", ondelete="SET NULL"), nullable=True)

    warehouse = relationship(
        "Warehouse", 
        back_populates="packages"
    )

    waybill = relationship(
        "Waybill", 
        back_populates="package", 
        uselist=False
    )
    trucks = relationship(
        "Truck", 
        secondary=package_truck, 
        back_populates="packages"
    )
class Waybill(Base):
    __tablename__ = "waybills"

    id = Column(Integer, primary_key=True, index=True)
    tracking_number = Column(String(100), unique=True, nullable=False, index=True)
    shipping_status = Column(String(100), nullable=False)
    
    package_id = Column(Integer, ForeignKey("packages.id", ondelete="CASCADE"), unique=True, nullable=False)

    package = relationship(
        "Package", 
        back_populates="waybill"
    )

class Truck(Base):
    __tablename__ = "trucks"

    id = Column(Integer, primary_key=True, index=True)
    license_plate = Column(String(50), unique=True, nullable=False, index=True)

    packages = relationship(
        "Package", 
        secondary=package_truck, 
        back_populates="trucks"
    )
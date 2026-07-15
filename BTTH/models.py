from sqlalchemy import Column,String,Integer,DateTime,Table,ForeignKey
from sqlalchemy.orm import relationship,declarative_base

Base = declarative_base()

class FleetModel(Base):
    __tablename__ = "fleet"

    id=Column(Integer,primary_key=True)
    name=Column(String(100),nullable=False)

    drivers = relationship("DriverModel",back_populates="fleet")


class DriverModel(Base):
    __tablename__ = "driver"

    id=Column(Integer,primary_key=True)
    full_name=Column(String(100),nullable=False)
    status=Column(String(20))
    fleet_id=Column(Integer,ForeignKey("fleet.id"))

    fleet = relationship("FleetModel", back_populates="drivers")
    cars = relationship("DriverModel", secondary="booking",back_populates="drivers")

class CarModel(Base):
    __tablename__ = "car"
    
    id=Column(Integer,primary_key=True)
    license_plate=Column(String(20),nullable=False)
    status=Column(String(20))
    
    drivers = relationship("DriverModel", secondary="booking",back_populates="cars")

class BookingModel(Base):
    __tablename__ = "booking"

    id=Column(Integer,primary_key=True)
    driver_id=Column(Integer,ForeignKey("driver.id"),primary_key=True)
    car_id=Column(Integer,ForeignKey("car.id"),primary_key=True)
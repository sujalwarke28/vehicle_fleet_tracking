import strawberry
from strawberry.types import Info
from typing import List, Optional
from datetime import datetime, date
from enum import Enum

from database import get_db_session
from models import (
    Vehicle as VehicleModel,
    Driver as DriverModel,
    Trip as TripModel,
    Maintenance as MaintenanceModel,
    FuelLog as FuelLogModel,
    VehicleStatus as VehicleStatusEnum,
    DriverStatus as DriverStatusEnum,
    MaintenanceType as MaintenanceTypeEnum,
)


# ============ ENUMS ============
@strawberry.enum
class VehicleStatus(Enum):
    AVAILABLE = "available"
    IN_USE = "in_use"
    MAINTENANCE = "maintenance"
    RETIRED = "retired"


@strawberry.enum
class DriverStatus(Enum):
    ACTIVE = "active"
    ON_LEAVE = "on_leave"
    TERMINATED = "terminated"


@strawberry.enum
class MaintenanceType(Enum):
    OIL_CHANGE = "oil_change"
    TIRE_ROTATION = "tire_rotation"
    INSPECTION = "inspection"
    REPAIR = "repair"


# ============ TYPES ============
@strawberry.type
class Driver:
    id: int
    name: str
    license_number: str
    phone: Optional[str]
    hire_date: date
    status: DriverStatus

    @strawberry.field
    def trips(self) -> List["Trip"]:
        db = get_db_session()
        try:
            trips = db.query(TripModel).filter(TripModel.driver_id == self.id).all()
            return [Trip.from_model(t) for t in trips]
        finally:
            db.close()

    @strawberry.field
    def fuel_logs(self) -> List["FuelLog"]:
        db = get_db_session()
        try:
            logs = db.query(FuelLogModel).filter(FuelLogModel.driver_id == self.id).all()
            return [FuelLog.from_model(f) for f in logs]
        finally:
            db.close()

    @classmethod
    def from_model(cls, model: DriverModel) -> "Driver":
        return cls(
            id=model.id,
            name=model.name,
            license_number=model.license_number,
            phone=model.phone,
            hire_date=model.hire_date,
            status=DriverStatus(model.status.value),
        )


@strawberry.type
class Trip:
    id: int
    vehicle_id: int
    driver_id: int
    start_time: datetime
    end_time: Optional[datetime]
    start_location: str
    end_location: Optional[str]
    distance: Optional[float]

    @strawberry.field
    def vehicle(self) -> "Vehicle":
        db = get_db_session()
        try:
            vehicle = db.query(VehicleModel).filter(VehicleModel.id == self.vehicle_id).first()
            return Vehicle.from_model(vehicle)
        finally:
            db.close()

    @strawberry.field
    def driver(self) -> Driver:
        db = get_db_session()
        try:
            driver = db.query(DriverModel).filter(DriverModel.id == self.driver_id).first()
            return Driver.from_model(driver)
        finally:
            db.close()

    @classmethod
    def from_model(cls, model: TripModel) -> "Trip":
        return cls(
            id=model.id,
            vehicle_id=model.vehicle_id,
            driver_id=model.driver_id,
            start_time=model.start_time,
            end_time=model.end_time,
            start_location=model.start_location,
            end_location=model.end_location,
            distance=model.distance,
        )


@strawberry.type
class Maintenance:
    id: int
    vehicle_id: int
    maintenance_type: MaintenanceType
    scheduled_date: date
    completed_date: Optional[date]
    cost: Optional[float]
    notes: Optional[str]

    @strawberry.field
    def vehicle(self) -> "Vehicle":
        db = get_db_session()
        try:
            vehicle = db.query(VehicleModel).filter(VehicleModel.id == self.vehicle_id).first()
            return Vehicle.from_model(vehicle)
        finally:
            db.close()

    @classmethod
    def from_model(cls, model: MaintenanceModel) -> "Maintenance":
        return cls(
            id=model.id,
            vehicle_id=model.vehicle_id,
            maintenance_type=MaintenanceType(model.maintenance_type.value),
            scheduled_date=model.scheduled_date,
            completed_date=model.completed_date,
            cost=model.cost,
            notes=model.notes,
        )


@strawberry.type
class FuelLog:
    id: int
    vehicle_id: int
    driver_id: int
    date: datetime
    liters: float
    cost: float
    odometer_reading: float

    @strawberry.field
    def vehicle(self) -> "Vehicle":
        db = get_db_session()
        try:
            vehicle = db.query(VehicleModel).filter(VehicleModel.id == self.vehicle_id).first()
            return Vehicle.from_model(vehicle)
        finally:
            db.close()

    @strawberry.field
    def driver(self) -> Driver:
        db = get_db_session()
        try:
            driver = db.query(DriverModel).filter(DriverModel.id == self.driver_id).first()
            return Driver.from_model(driver)
        finally:
            db.close()

    @classmethod
    def from_model(cls, model: FuelLogModel) -> "FuelLog":
        return cls(
            id=model.id,
            vehicle_id=model.vehicle_id,
            driver_id=model.driver_id,
            date=model.date,
            liters=model.liters,
            cost=model.cost,
            odometer_reading=model.odometer_reading,
        )


@strawberry.type
class Vehicle:
    id: int
    license_plate: str
    make: str
    model: str
    year: int
    status: VehicleStatus
    mileage: float
    fuel_level: float

    @strawberry.field
    def trips(self) -> List[Trip]:
        db = get_db_session()
        try:
            trips = db.query(TripModel).filter(TripModel.vehicle_id == self.id).all()
            return [Trip.from_model(t) for t in trips]
        finally:
            db.close()

    @strawberry.field
    def maintenance(self) -> List[Maintenance]:
        db = get_db_session()
        try:
            records = db.query(MaintenanceModel).filter(MaintenanceModel.vehicle_id == self.id).all()
            return [Maintenance.from_model(m) for m in records]
        finally:
            db.close()

    @strawberry.field
    def fuel_logs(self) -> List[FuelLog]:
        db = get_db_session()
        try:
            logs = db.query(FuelLogModel).filter(FuelLogModel.vehicle_id == self.id).all()
            return [FuelLog.from_model(f) for f in logs]
        finally:
            db.close()

    @classmethod
    def from_model(cls, model: VehicleModel) -> "Vehicle":
        return cls(
            id=model.id,
            license_plate=model.license_plate,
            make=model.make,
            model=model.model,
            year=model.year,
            status=VehicleStatus(model.status.value),
            mileage=model.mileage,
            fuel_level=model.fuel_level,
        )


# ============ INPUT TYPES ============
@strawberry.input
class CreateVehicleInput:
    license_plate: str
    make: str
    model: str
    year: int
    mileage: Optional[float] = 0.0
    fuel_level: Optional[float] = 100.0


@strawberry.input
class UpdateVehicleInput:
    id: int
    status: Optional[VehicleStatus] = None
    mileage: Optional[float] = None
    fuel_level: Optional[float] = None


@strawberry.input
class CreateDriverInput:
    name: str
    license_number: str
    phone: Optional[str] = None
    hire_date: date


@strawberry.input
class UpdateDriverInput:
    id: int
    phone: Optional[str] = None
    status: Optional[DriverStatus] = None


@strawberry.input
class StartTripInput:
    vehicle_id: int
    driver_id: int
    start_location: str


@strawberry.input
class EndTripInput:
    trip_id: int
    end_location: str
    distance: float


@strawberry.input
class ScheduleMaintenanceInput:
    vehicle_id: int
    maintenance_type: MaintenanceType
    scheduled_date: date
    notes: Optional[str] = None


@strawberry.input
class CompleteMaintenanceInput:
    maintenance_id: int
    cost: float
    notes: Optional[str] = None


@strawberry.input
class AddFuelLogInput:
    vehicle_id: int
    driver_id: int
    liters: float
    cost: float
    odometer_reading: float


# ============ MUTATION PAYLOADS ============
@strawberry.type
class VehiclePayload:
    vehicle: Optional[Vehicle] = None
    error: Optional[str] = None


@strawberry.type
class DriverPayload:
    driver: Optional[Driver] = None
    error: Optional[str] = None


@strawberry.type
class TripPayload:
    trip: Optional[Trip] = None
    error: Optional[str] = None


@strawberry.type
class MaintenancePayload:
    maintenance: Optional[Maintenance] = None
    error: Optional[str] = None


@strawberry.type
class FuelLogPayload:
    fuel_log: Optional[FuelLog] = None
    error: Optional[str] = None


# ============ QUERIES ============
@strawberry.type
class Query:
    @strawberry.field
    def vehicles(self) -> List[Vehicle]:
        """Get all vehicles."""
        db = get_db_session()
        try:
            vehicles = db.query(VehicleModel).all()
            return [Vehicle.from_model(v) for v in vehicles]
        finally:
            db.close()

    @strawberry.field
    def vehicle(self, id: int) -> Optional[Vehicle]:
        """Get a specific vehicle by ID."""
        db = get_db_session()
        try:
            vehicle = db.query(VehicleModel).filter(VehicleModel.id == id).first()
            if vehicle:
                return Vehicle.from_model(vehicle)
            return None
        finally:
            db.close()

    @strawberry.field
    def available_vehicles(self) -> List[Vehicle]:
        """Get all available vehicles."""
        db = get_db_session()
        try:
            vehicles = db.query(VehicleModel).filter(
                VehicleModel.status == VehicleStatusEnum.AVAILABLE
            ).all()
            return [Vehicle.from_model(v) for v in vehicles]
        finally:
            db.close()

    @strawberry.field
    def drivers(self) -> List[Driver]:
        """Get all drivers."""
        db = get_db_session()
        try:
            drivers = db.query(DriverModel).all()
            return [Driver.from_model(d) for d in drivers]
        finally:
            db.close()

    @strawberry.field
    def driver(self, id: int) -> Optional[Driver]:
        """Get a specific driver by ID."""
        db = get_db_session()
        try:
            driver = db.query(DriverModel).filter(DriverModel.id == id).first()
            if driver:
                return Driver.from_model(driver)
            return None
        finally:
            db.close()

    @strawberry.field
    def available_drivers(self) -> List[Driver]:
        """Get all available (active) drivers who are not currently on a trip."""
        db = get_db_session()
        try:
            # Get active drivers
            active_drivers = db.query(DriverModel).filter(
                DriverModel.status == DriverStatusEnum.ACTIVE
            ).all()
            
            # Filter out drivers who are currently on a trip (trip with no end_time)
            available = []
            for driver in active_drivers:
                active_trip = db.query(TripModel).filter(
                    TripModel.driver_id == driver.id,
                    TripModel.end_time == None
                ).first()
                if not active_trip:
                    available.append(Driver.from_model(driver))
            
            return available
        finally:
            db.close()

    @strawberry.field
    def trips(self) -> List[Trip]:
        """Get all trips."""
        db = get_db_session()
        try:
            trips = db.query(TripModel).all()
            return [Trip.from_model(t) for t in trips]
        finally:
            db.close()

    @strawberry.field
    def trip(self, id: int) -> Optional[Trip]:
        """Get a specific trip by ID."""
        db = get_db_session()
        try:
            trip = db.query(TripModel).filter(TripModel.id == id).first()
            if trip:
                return Trip.from_model(trip)
            return None
        finally:
            db.close()

    @strawberry.field
    def maintenance_records(self) -> List[Maintenance]:
        """Get all maintenance records."""
        db = get_db_session()
        try:
            records = db.query(MaintenanceModel).all()
            return [Maintenance.from_model(m) for m in records]
        finally:
            db.close()

    @strawberry.field
    def fuel_logs(self) -> List[FuelLog]:
        """Get all fuel logs."""
        db = get_db_session()
        try:
            logs = db.query(FuelLogModel).all()
            return [FuelLog.from_model(f) for f in logs]
        finally:
            db.close()


# ============ MUTATIONS ============
@strawberry.type
class Mutation:
    @strawberry.mutation
    def create_vehicle(self, input: CreateVehicleInput) -> VehiclePayload:
        """Create a new vehicle."""
        db = get_db_session()
        try:
            # Check if license plate already exists
            existing = db.query(VehicleModel).filter(
                VehicleModel.license_plate == input.license_plate
            ).first()
            if existing:
                return VehiclePayload(error="Vehicle with this license plate already exists")

            vehicle = VehicleModel(
                license_plate=input.license_plate,
                make=input.make,
                model=input.model,
                year=input.year,
                mileage=input.mileage or 0.0,
                fuel_level=input.fuel_level or 100.0,
                status=VehicleStatusEnum.AVAILABLE,
            )
            db.add(vehicle)
            db.commit()
            db.refresh(vehicle)
            return VehiclePayload(vehicle=Vehicle.from_model(vehicle))
        except Exception as e:
            db.rollback()
            return VehiclePayload(error=str(e))
        finally:
            db.close()

    @strawberry.mutation
    def update_vehicle(self, input: UpdateVehicleInput) -> VehiclePayload:
        """Update a vehicle's status, mileage, or fuel level."""
        db = get_db_session()
        try:
            vehicle = db.query(VehicleModel).filter(VehicleModel.id == input.id).first()
            if not vehicle:
                return VehiclePayload(error="Vehicle not found")

            if input.status is not None:
                vehicle.status = VehicleStatusEnum(input.status.value)
            if input.mileage is not None:
                vehicle.mileage = input.mileage
            if input.fuel_level is not None:
                vehicle.fuel_level = input.fuel_level

            db.commit()
            db.refresh(vehicle)
            return VehiclePayload(vehicle=Vehicle.from_model(vehicle))
        except Exception as e:
            db.rollback()
            return VehiclePayload(error=str(e))
        finally:
            db.close()

    @strawberry.mutation
    def create_driver(self, input: CreateDriverInput) -> DriverPayload:
        """Create a new driver."""
        db = get_db_session()
        try:
            # Check if license number already exists
            existing = db.query(DriverModel).filter(
                DriverModel.license_number == input.license_number
            ).first()
            if existing:
                return DriverPayload(error="Driver with this license number already exists")

            driver = DriverModel(
                name=input.name,
                license_number=input.license_number,
                phone=input.phone,
                hire_date=input.hire_date,
                status=DriverStatusEnum.ACTIVE,
            )
            db.add(driver)
            db.commit()
            db.refresh(driver)
            return DriverPayload(driver=Driver.from_model(driver))
        except Exception as e:
            db.rollback()
            return DriverPayload(error=str(e))
        finally:
            db.close()

    @strawberry.mutation
    def update_driver(self, input: UpdateDriverInput) -> DriverPayload:
        """Update a driver's phone or status."""
        db = get_db_session()
        try:
            driver = db.query(DriverModel).filter(DriverModel.id == input.id).first()
            if not driver:
                return DriverPayload(error="Driver not found")

            if input.phone is not None:
                driver.phone = input.phone
            if input.status is not None:
                driver.status = DriverStatusEnum(input.status.value)

            db.commit()
            db.refresh(driver)
            return DriverPayload(driver=Driver.from_model(driver))
        except Exception as e:
            db.rollback()
            return DriverPayload(error=str(e))
        finally:
            db.close()

    @strawberry.mutation
    def start_trip(self, input: StartTripInput) -> TripPayload:
        """Start a new trip. Vehicle must be available and driver must be active."""
        db = get_db_session()
        try:
            # Check vehicle exists and is available
            vehicle = db.query(VehicleModel).filter(VehicleModel.id == input.vehicle_id).first()
            if not vehicle:
                return TripPayload(error="Vehicle not found")
            if vehicle.status != VehicleStatusEnum.AVAILABLE:
                return TripPayload(error="Vehicle is not available (current status: {})".format(vehicle.status.value))

            # Check driver exists and is active
            driver = db.query(DriverModel).filter(DriverModel.id == input.driver_id).first()
            if not driver:
                return TripPayload(error="Driver not found")
            if driver.status != DriverStatusEnum.ACTIVE:
                return TripPayload(error="Driver is not active")

            # Check driver is not already on a trip
            active_trip = db.query(TripModel).filter(
                TripModel.driver_id == input.driver_id,
                TripModel.end_time == None
            ).first()
            if active_trip:
                return TripPayload(error="Driver is already on a trip")

            # Create trip and update vehicle status
            trip = TripModel(
                vehicle_id=input.vehicle_id,
                driver_id=input.driver_id,
                start_location=input.start_location,
                start_time=datetime.utcnow(),
            )
            vehicle.status = VehicleStatusEnum.IN_USE

            db.add(trip)
            db.commit()
            db.refresh(trip)
            return TripPayload(trip=Trip.from_model(trip))
        except Exception as e:
            db.rollback()
            return TripPayload(error=str(e))
        finally:
            db.close()

    @strawberry.mutation
    def end_trip(self, input: EndTripInput) -> TripPayload:
        """End a trip. Updates vehicle status, mileage, and records trip details."""
        db = get_db_session()
        try:
            trip = db.query(TripModel).filter(TripModel.id == input.trip_id).first()
            if not trip:
                return TripPayload(error="Trip not found")
            if trip.end_time is not None:
                return TripPayload(error="Trip has already ended")

            # Update trip
            trip.end_time = datetime.utcnow()
            trip.end_location = input.end_location
            trip.distance = input.distance

            # Update vehicle status and mileage
            vehicle = db.query(VehicleModel).filter(VehicleModel.id == trip.vehicle_id).first()
            vehicle.status = VehicleStatusEnum.AVAILABLE
            vehicle.mileage += input.distance

            # Decrease fuel level based on distance (simple calculation: 0.1% per km)
            fuel_used = input.distance * 0.1
            vehicle.fuel_level = max(0, vehicle.fuel_level - fuel_used)

            db.commit()
            db.refresh(trip)
            return TripPayload(trip=Trip.from_model(trip))
        except Exception as e:
            db.rollback()
            return TripPayload(error=str(e))
        finally:
            db.close()

    @strawberry.mutation
    def schedule_maintenance(self, input: ScheduleMaintenanceInput) -> MaintenancePayload:
        """Schedule maintenance for a vehicle."""
        db = get_db_session()
        try:
            vehicle = db.query(VehicleModel).filter(VehicleModel.id == input.vehicle_id).first()
            if not vehicle:
                return MaintenancePayload(error="Vehicle not found")

            maintenance = MaintenanceModel(
                vehicle_id=input.vehicle_id,
                maintenance_type=MaintenanceTypeEnum(input.maintenance_type.value),
                scheduled_date=input.scheduled_date,
                notes=input.notes,
            )
            db.add(maintenance)
            db.commit()
            db.refresh(maintenance)
            return MaintenancePayload(maintenance=Maintenance.from_model(maintenance))
        except Exception as e:
            db.rollback()
            return MaintenancePayload(error=str(e))
        finally:
            db.close()

    @strawberry.mutation
    def complete_maintenance(self, input: CompleteMaintenanceInput) -> MaintenancePayload:
        """Mark maintenance as complete."""
        db = get_db_session()
        try:
            maintenance = db.query(MaintenanceModel).filter(
                MaintenanceModel.id == input.maintenance_id
            ).first()
            if not maintenance:
                return MaintenancePayload(error="Maintenance record not found")
            if maintenance.completed_date is not None:
                return MaintenancePayload(error="Maintenance already completed")

            maintenance.completed_date = date.today()
            maintenance.cost = input.cost
            if input.notes:
                maintenance.notes = input.notes

            # Make vehicle available again if it was in maintenance
            vehicle = db.query(VehicleModel).filter(VehicleModel.id == maintenance.vehicle_id).first()
            if vehicle.status == VehicleStatusEnum.MAINTENANCE:
                vehicle.status = VehicleStatusEnum.AVAILABLE

            db.commit()
            db.refresh(maintenance)
            return MaintenancePayload(maintenance=Maintenance.from_model(maintenance))
        except Exception as e:
            db.rollback()
            return MaintenancePayload(error=str(e))
        finally:
            db.close()

    @strawberry.mutation
    def add_fuel_log(self, input: AddFuelLogInput) -> FuelLogPayload:
        """Add a fuel log entry. Updates vehicle fuel level."""
        db = get_db_session()
        try:
            vehicle = db.query(VehicleModel).filter(VehicleModel.id == input.vehicle_id).first()
            if not vehicle:
                return FuelLogPayload(error="Vehicle not found")

            driver = db.query(DriverModel).filter(DriverModel.id == input.driver_id).first()
            if not driver:
                return FuelLogPayload(error="Driver not found")

            fuel_log = FuelLogModel(
                vehicle_id=input.vehicle_id,
                driver_id=input.driver_id,
                liters=input.liters,
                cost=input.cost,
                odometer_reading=input.odometer_reading,
                date=datetime.utcnow(),
            )

            # Update vehicle fuel level (simple: add proportional amount, cap at 100)
            fuel_added = min(input.liters * 2, 100 - vehicle.fuel_level)  # Assume 50L tank
            vehicle.fuel_level = min(100, vehicle.fuel_level + fuel_added)
            vehicle.mileage = max(vehicle.mileage, input.odometer_reading)

            db.add(fuel_log)
            db.commit()
            db.refresh(fuel_log)
            return FuelLogPayload(fuel_log=FuelLog.from_model(fuel_log))
        except Exception as e:
            db.rollback()
            return FuelLogPayload(error=str(e))
        finally:
            db.close()

    @strawberry.mutation
    def set_vehicle_maintenance(self, vehicle_id: int) -> VehiclePayload:
        """Set a vehicle status to maintenance."""
        db = get_db_session()
        try:
            vehicle = db.query(VehicleModel).filter(VehicleModel.id == vehicle_id).first()
            if not vehicle:
                return VehiclePayload(error="Vehicle not found")
            if vehicle.status == VehicleStatusEnum.IN_USE:
                return VehiclePayload(error="Cannot set to maintenance while vehicle is in use")

            vehicle.status = VehicleStatusEnum.MAINTENANCE
            db.commit()
            db.refresh(vehicle)
            return VehiclePayload(vehicle=Vehicle.from_model(vehicle))
        except Exception as e:
            db.rollback()
            return VehiclePayload(error=str(e))
        finally:
            db.close()


# Create the schema
schema = strawberry.Schema(query=Query, mutation=Mutation)

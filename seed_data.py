"""
Seed script to populate the database with sample data for testing.
Run this script after starting the application at least once to create the database.
"""
from datetime import date, datetime, timedelta
from database import init_db, get_db_session
from models import (
    Vehicle, Driver, Trip, Maintenance, FuelLog,
    VehicleStatus, DriverStatus, MaintenanceType
)


def seed_database():
    """Seed the database with sample data."""
    # Initialize database 
    init_db()
    
    db = get_db_session()
    
    try:
        # Check if data already exists
        existing_vehicles = db.query(Vehicle).count()
        if existing_vehicles > 0:
            print("Database already has data. Skipping seed.")
            return
        
        # ============ CREATE VEHICLES ============
        vehicles = [
            Vehicle(
                license_plate="ABC-1234",
                make="Toyota",
                model="Hilux",
                year=2022,
                status=VehicleStatus.AVAILABLE,
                mileage=15000.0,
                fuel_level=85.0
            ),
            Vehicle(
                license_plate="XYZ-5678",
                make="Ford",
                model="Transit",
                year=2021,
                status=VehicleStatus.AVAILABLE,
                mileage=42000.0,
                fuel_level=60.0
            ),
            Vehicle(
                license_plate="DEF-9012",
                make="Mercedes",
                model="Sprinter",
                year=2023,
                status=VehicleStatus.AVAILABLE,
                mileage=8000.0,
                fuel_level=95.0
            ),
            Vehicle(
                license_plate="GHI-3456",
                make="Volkswagen",
                model="Crafter",
                year=2020,
                status=VehicleStatus.MAINTENANCE,
                mileage=78000.0,
                fuel_level=40.0
            ),
            Vehicle(
                license_plate="JKL-7890",
                make="Isuzu",
                model="NPR",
                year=2019,
                status=VehicleStatus.RETIRED,
                mileage=150000.0,
                fuel_level=20.0
            ),
        ]
        
        for vehicle in vehicles:
            db.add(vehicle)
        
        # ============ CREATE DRIVERS ============
        drivers = [
            Driver(
                name="John Smith",
                license_number="DL-001-2020",
                phone="+1-555-0101",
                hire_date=date(2020, 3, 15),
                status=DriverStatus.ACTIVE
            ),
            Driver(
                name="Maria Garcia",
                license_number="DL-002-2019",
                phone="+1-555-0102",
                hire_date=date(2019, 7, 22),
                status=DriverStatus.ACTIVE
            ),
            Driver(
                name="David Wilson",
                license_number="DL-003-2021",
                phone="+1-555-0103",
                hire_date=date(2021, 1, 10),
                status=DriverStatus.ACTIVE
            ),
            Driver(
                name="Sarah Johnson",
                license_number="DL-004-2018",
                phone="+1-555-0104",
                hire_date=date(2018, 11, 5),
                status=DriverStatus.ON_LEAVE
            ),
            Driver(
                name="Michael Brown",
                license_number="DL-005-2022",
                phone="+1-555-0105",
                hire_date=date(2022, 6, 1),
                status=DriverStatus.ACTIVE
            ),
        ]
        
        for driver in drivers:
            db.add(driver)
        
        db.commit()
        
        # ============ CREATE COMPLETED TRIPS ============
        trips = [
            Trip(
                vehicle_id=1,
                driver_id=1,
                start_time=datetime.now() - timedelta(days=7, hours=8),
                end_time=datetime.now() - timedelta(days=7, hours=4),
                start_location="Warehouse A",
                end_location="Distribution Center B",
                distance=45.5
            ),
            Trip(
                vehicle_id=2,
                driver_id=2,
                start_time=datetime.now() - timedelta(days=5, hours=10),
                end_time=datetime.now() - timedelta(days=5, hours=6),
                start_location="Main Office",
                end_location="Client Site C",
                distance=78.2
            ),
            Trip(
                vehicle_id=1,
                driver_id=3,
                start_time=datetime.now() - timedelta(days=3, hours=9),
                end_time=datetime.now() - timedelta(days=3, hours=5),
                start_location="Warehouse A",
                end_location="Port Terminal",
                distance=120.0
            ),
            Trip(
                vehicle_id=3,
                driver_id=1,
                start_time=datetime.now() - timedelta(days=1, hours=7),
                end_time=datetime.now() - timedelta(days=1, hours=3),
                start_location="Distribution Center B",
                end_location="Retail Store D",
                distance=35.8
            ),
        ]
        
        for trip in trips:
            db.add(trip)
        
        # ============ CREATE MAINTENANCE RECORDS ============
        maintenance_records = [
            Maintenance(
                vehicle_id=1,
                maintenance_type=MaintenanceType.OIL_CHANGE,
                scheduled_date=date.today() - timedelta(days=30),
                completed_date=date.today() - timedelta(days=28),
                cost=150.00,
                notes="Regular oil change with synthetic oil"
            ),
            Maintenance(
                vehicle_id=2,
                maintenance_type=MaintenanceType.TIRE_ROTATION,
                scheduled_date=date.today() - timedelta(days=14),
                completed_date=date.today() - timedelta(days=14),
                cost=80.00,
                notes="Rotated all 4 tires"
            ),
            Maintenance(
                vehicle_id=4,
                maintenance_type=MaintenanceType.REPAIR,
                scheduled_date=date.today() - timedelta(days=2),
                completed_date=None,
                cost=None,
                notes="Transmission issues - currently being repaired"
            ),
            Maintenance(
                vehicle_id=3,
                maintenance_type=MaintenanceType.INSPECTION,
                scheduled_date=date.today() + timedelta(days=7),
                completed_date=None,
                cost=None,
                notes="Annual safety inspection due"
            ),
            Maintenance(
                vehicle_id=1,
                maintenance_type=MaintenanceType.TIRE_ROTATION,
                scheduled_date=date.today() + timedelta(days=14),
                completed_date=None,
                cost=None,
                notes="Scheduled tire rotation"
            ),
        ]
        
        for maintenance in maintenance_records:
            db.add(maintenance)
        
        # ============ CREATE FUEL LOGS ============
        fuel_logs = [
            FuelLog(
                vehicle_id=1,
                driver_id=1,
                date=datetime.now() - timedelta(days=6),
                liters=45.0,
                cost=67.50,
                odometer_reading=15200.0
            ),
            FuelLog(
                vehicle_id=2,
                driver_id=2,
                date=datetime.now() - timedelta(days=4),
                liters=60.0,
                cost=90.00,
                odometer_reading=42300.0
            ),
            FuelLog(
                vehicle_id=3,
                driver_id=3,
                date=datetime.now() - timedelta(days=2),
                liters=55.0,
                cost=82.50,
                odometer_reading=8100.0
            ),
            FuelLog(
                vehicle_id=1,
                driver_id=1,
                date=datetime.now() - timedelta(days=1),
                liters=40.0,
                cost=60.00,
                odometer_reading=15350.0
            ),
        ]
        
        for fuel_log in fuel_logs:
            db.add(fuel_log)
        
        db.commit()
        
        print("=" * 50)
        print("Database seeded successfully!")
        print("=" * 50)
        print(f"Created {len(vehicles)} vehicles")
        print(f"Created {len(drivers)} drivers")
        print(f"Created {len(trips)} trips")
        print(f"Created {len(maintenance_records)} maintenance records")
        print(f"Created {len(fuel_logs)} fuel logs")
        print("=" * 50)
        
    except Exception as e:
        db.rollback()
        print(f"Error seeding database: {e}")
        raise
    finally:
        db.close()


if __name__ == "__main__":
    seed_database()

# Fleet Management GraphQL API

A GraphQL API for managing vehicles, drivers, trips, and maintenance schedules.

## Tech Stack

- **Python 3.8+**
- **FastAPI** - Modern, fast web framework
- **Strawberry GraphQL** - Python GraphQL library
- **SQLAlchemy** - SQL toolkit and ORM
- **SQLite** - Lightweight database
- **Uvicorn** - ASGI server

## Quick Start

### 1. Create Virtual Environment (Optional but Recommended)

```bash
python3 -m venv venv
source venv/bin/activate  # On macOS/Linux
# or
venv\Scripts\activate  # On Windows
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Seed the Database (Optional)

```bash
python seed_data.py
```

This creates sample data for testing.

### 4. Run the Server

```bash
uvicorn main:app --reload
```

Or simply:

```bash
python main.py
```

### 5. Access GraphiQL

Open your browser and go to: **http://localhost:8000/graphql**

GraphiQL is a web-based IDE where you can write and test GraphQL queries.

---

## Example Queries

### Get All Vehicles

```graphql
query {
  vehicles {
    id
    licensePlate
    make
    model
    status
    fuelLevel
  }
}
```

### Get Vehicle with Trip History

```graphql
query {
  vehicle(id: 1) {
    licensePlate
    trips {
      driver { name }
      startLocation
      endLocation
      distance
    }
    maintenance {
      maintenanceType
      scheduledDate
    }
  }
}
```

### Get Available Drivers

```graphql
query {
  availableDrivers {
    id
    name
    licenseNumber
  }
}
```

### Get All Trips

```graphql
query {
  trips {
    id
    startLocation
    endLocation
    distance
    startTime
    endTime
    vehicle {
      licensePlate
    }
    driver {
      name
    }
  }
}
```

---

## Example Mutations

### Create a Vehicle

```graphql
mutation {
  createVehicle(input: {
    licensePlate: "NEW-1234"
    make: "Honda"
    model: "Accord"
    year: 2024
  }) {
    vehicle {
      id
      licensePlate
      status
    }
    error
  }
}
```

### Create a Driver

```graphql
mutation {
  createDriver(input: {
    name: "Alice Cooper"
    licenseNumber: "DL-NEW-001"
    phone: "+1-555-9999"
    hireDate: "2024-01-15"
  }) {
    driver {
      id
      name
      status
    }
    error
  }
}
```

### Start a Trip

```graphql
mutation {
  startTrip(input: {
    vehicleId: 1
    driverId: 1
    startLocation: "Warehouse A"
  }) {
    trip {
      id
      startTime
      startLocation
    }
    error
  }
}
```

### End a Trip

```graphql
mutation {
  endTrip(input: {
    tripId: 1
    endLocation: "Warehouse B"
    distance: 45.5
  }) {
    trip {
      id
      endTime
      distance
    }
    error
  }
}
```

### Schedule Maintenance

```graphql
mutation {
  scheduleMaintenance(input: {
    vehicleId: 1
    maintenanceType: OIL_CHANGE
    scheduledDate: "2024-03-01"
    notes: "Routine oil change"
  }) {
    maintenance {
      id
      maintenanceType
      scheduledDate
    }
    error
  }
}
```

### Add Fuel Log

```graphql
mutation {
  addFuelLog(input: {
    vehicleId: 1
    driverId: 1
    liters: 50.0
    cost: 75.00
    odometerReading: 15500.0
  }) {
    fuelLog {
      id
      liters
      cost
    }
    error
  }
}
```

---

## Database Models

| Model | Fields |
|-------|--------|
| **Vehicle** | id, license_plate, make, model, year, status, mileage, fuel_level |
| **Driver** | id, name, license_number, phone, hire_date, status |
| **Trip** | id, vehicle_id, driver_id, start_time, end_time, start_location, end_location, distance |
| **Maintenance** | id, vehicle_id, maintenance_type, scheduled_date, completed_date, cost, notes |
| **FuelLog** | id, vehicle_id, driver_id, date, liters, cost, odometer_reading |

### Enums

- **VehicleStatus**: AVAILABLE, IN_USE, MAINTENANCE, RETIRED
- **DriverStatus**: ACTIVE, ON_LEAVE, TERMINATED
- **MaintenanceType**: OIL_CHANGE, TIRE_ROTATION, INSPECTION, REPAIR

---

## Project Structure

```
GraphQL_Mini_Project/
├── main.py           # FastAPI application entry point
├── schema.py         # GraphQL schema (types, queries, mutations)
├── models.py         # SQLAlchemy database models
├── database.py       # Database connection setup
├── seed_data.py      # Script to populate sample data
├── requirements.txt  # Python dependencies
└── README.md         # This file
```

---

## Test Cases

1. ✅ Vehicles display current status
2. ✅ Trip history shows all trips per vehicle
3. ✅ Fuel level updates after fuel log
4. ✅ Maintenance scheduled correctly
5. ✅ Cannot assign vehicle already in use
6. ✅ Driver availability tracked
7. ✅ Mileage increases after trips

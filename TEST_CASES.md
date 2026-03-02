# Fleet Management GraphQL API - Test Cases

## Keyboard Shortcuts (GraphiQL)

| Action | Shortcut |
|--------|----------|
| Prettify query | Shift-Ctrl-P |
| Merge fragments | Shift-Ctrl-M |
| Run Query | Ctrl-Enter |
| Auto Complete | Ctrl-Space |

---

## Test Cases

### 1. Create A Vehicle
Creates a new vehicle in the fleet system.

```graphql
mutation {
  createVehicle(input: {
    licensePlate: "MZD-2811"
    make: "Mazda"
    model: "TV S3"
    year: 2024
    mileage: 0
    fuelLevel: 100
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

---

### 2. Get All Vehicles
Retrieves a list of all vehicles in the system.

```graphql
query {
  vehicles {
    id
    licensePlate
    make
    model
    year
  }
}
```

---

### 3. Get Vehicle by ID
Fetches details of a specific vehicle using its ID.

```graphql
query {
  vehicle(id: 6) {
    id
    licensePlate
    make
    model
    status
  }
}
```

---

### 4. Get Available Vehicles
Returns only vehicles with status "AVAILABLE".

```graphql
query {
  availableVehicles {
    id
    licensePlate
    status
  }
}
```

---

### 5. Create a New Driver
Registers a new driver in the system.

```graphql
mutation {
  createDriver(input: {
    name: "Rohan"
    licenseNumber: "MZD-2811"
    phone: "+91 88998 99087"
    hireDate: "2026-02-25"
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

---

### 6. Start a Trip
Initiates a new trip, setting vehicle status to IN_USE.

```graphql
mutation {
  startTrip(input: {
    vehicleId: 6
    driverId: 6
    startLocation: "Main Office"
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

---

### 7. Verify Vehicle Status Using ID
Checks the current status of a vehicle after starting a trip.

```graphql
query {
  vehicle(id: 6) {
    licensePlate
    status
  }
}
```

---

### 8. End Trip
Completes an ongoing trip and updates vehicle mileage.

```graphql
mutation {
  endTrip(input: {
    tripId: 6
    endLocation: "Home"
    distance: 30
  }) {
    trip {
      id
      endTime
      endLocation
      distance
    }
    error
  }
}
```

---

### 9. Schedule Maintenance
Schedules a maintenance appointment for a vehicle.

```graphql
mutation {
  scheduleMaintenance(input: {
    vehicleId: 6
    maintenanceType: OIL_CHANGE
    scheduledDate: "2026-03-15"
    notes: "Routine 10k service"
  }) {
    maintenance {
      id
      maintenanceType
      scheduledDate
      notes
    }
    error
  }
}
```

---

### 10. Complete Maintenance
Marks a scheduled maintenance as completed with cost details.

```graphql
mutation {
  completeMaintenance(input: {
    maintenanceId: 7
    cost: 250.00
    notes: "Completed with synthetic oil"
  }) {
    maintenance {
      id
      completedDate
      cost
      notes
    }
    error
  }
}
```

---

### 11. Verify Vehicle Back to Available
Confirms vehicle status returns to AVAILABLE after maintenance.

```graphql
query {
  vehicle(id: 6) {
    status
  }
}
```

---

### 12. Update Vehicle Status Manually
Manually updates vehicle fuel level and status.

```graphql
mutation {
  updateVehicle(input: {
    id: 6
    fuelLevel: 90.0
    status: AVAILABLE
  }) {
    vehicle {
      id
      fuelLevel
      status
    }
    error
  }
}
```

---

### 13. Verify Available Drivers
Lists all drivers who are active and not currently on a trip.

```graphql
query {
  availableDrivers {
    id
    name
  }
}
```

---

## Summary

| # | Operation | Type | Description |
|---|-----------|------|-------------|
| 1 | Create Vehicle | Mutation | Add new vehicle to fleet |
| 2 | Get All Vehicles | Query | List all vehicles |
| 3 | Get Vehicle by ID | Query | Fetch specific vehicle |
| 4 | Get Available Vehicles | Query | List available vehicles only |
| 5 | Create Driver | Mutation | Register new driver |
| 6 | Start Trip | Mutation | Begin trip, vehicle→IN_USE |
| 7 | Verify Vehicle Status | Query | Check vehicle status |
| 8 | End Trip | Mutation | Complete trip, update mileage |
| 9 | Schedule Maintenance | Mutation | Book maintenance |
| 10 | Complete Maintenance | Mutation | Mark maintenance done |
| 11 | Verify Available Status | Query | Confirm status after maintenance |
| 12 | Update Vehicle | Mutation | Manual vehicle update |
| 13 | Get Available Drivers | Query | List active drivers not on trip |

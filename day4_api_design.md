# Rwanda Health Facilities API, Design Spec

## Endpoints

### GET /facilities
- Returns: list of all facilities
- Success: 200 OK
- Failure: 500 Internal Server Error

### GET /facilities/{id}
- Returns: one facility by id
- Success: 200 OK
- Failure: 404 Not Found

### GET /facilities?district=Gasabo
- Returns: filtered list by district
- Success: 200 OK
- Failure: 404 Not Found

### GET /facilities?type=hospital
- Returns: filtered list by type
- Success: 200 OK
- Failure: 404 Not Found

### POST /facilities
- Adds a new facility
- Requires: Basic Auth
- Success: 201 Created
- Failure: 400 Bad Request
- Failure: 401 Unauthorized
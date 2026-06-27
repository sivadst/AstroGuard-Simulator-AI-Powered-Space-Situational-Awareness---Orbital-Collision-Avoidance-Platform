# API Documentation

## WebSocket Stream
**Endpoint:** `ws://localhost:8000/ws/stream`

Streams continuous simulation state updates.
Payload format:
```json
{
  "time": "2024-05-18T10:00:00Z",
  "time_multiplier": 60,
  "satellites": [...],
  "debris": [...],
  "conjunctions": [...],
  "assessments": [...],
  "maneuvers": [...],
  "stats": {...}
}
```

# Folder Structure

```
/
├── backend/                  # Python FastAPI Backend
│   ├── app/                  # Application code
│   │   ├── advisor.py        # AI Mission Advisor logic
│   │   ├── database.py       # SQLite database configuration
│   │   ├── main.py           # FastAPI entrypoint
│   │   ├── models.py         # Pydantic models
│   │   ├── physics.py        # Orbital mechanics engine
│   │   └── simulation.py     # Simulation loop
│   ├── tests/                # Pytest tests
│   ├── Dockerfile
│   └── requirements.txt
├── frontend/                 # Next.js Frontend
│   ├── public/               # Static assets (3D textures)
│   ├── src/                  # Application code
│   │   ├── app/              # Next.js pages & layout
│   │   ├── components/       # React components (EarthViewer, Dashboard)
│   │   ├── hooks/            # Custom hooks (useWebSocket)
│   │   └── types.ts          # TypeScript interfaces
│   ├── Dockerfile
│   ├── package.json
│   └── tailwind.config.ts
├── docker-compose.yml        # Docker Compose configuration
└── *.md                      # Documentation files
```

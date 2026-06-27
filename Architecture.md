# AstroGuard Simulator Architecture

## Overview
AstroGuard is a real-time Space Situational Awareness (SSA) platform simulating orbital mechanics and collision detection.

### Frontend
- **Framework:** Next.js 15 (React 19)
- **Styling:** TailwindCSS with shadcn/ui and custom glassmorphism.
- **3D Engine:** Three.js and React Three Fiber for rendering Earth, satellites, and debris with high performance.
- **Data Flow:** WebSockets for real-time one-way data streaming from the backend.

### Backend
- **Framework:** FastAPI for REST and WebSockets.
- **Physics Engine:** Python custom propagation loop approximating Keplerian elements for 100 satellites and 500 debris objects continuously.
- **Collision Detection:** Distance-based proximity detection using numpy vectorized math for efficiency.
- **AI Advisor:** A robust Simulation-First rule engine generating synthetic intelligence reports and maneuver plans for high-risk conjunctions.

### Deployment
- Dockerized setup with Compose for easy local evaluation.
- Ready for deployment on platforms like Vercel (frontend) and Railway/Render (backend).

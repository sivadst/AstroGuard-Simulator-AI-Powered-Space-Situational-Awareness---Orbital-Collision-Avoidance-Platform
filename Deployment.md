# Deployment Guide

## Production Deployment

### Frontend (Vercel)
1. Push code to GitHub.
2. Import the project into Vercel.
3. Set the Root Directory to `frontend`.
4. Set Environment Variable `NEXT_PUBLIC_API_URL` to your production backend WebSocket URL.
5. Deploy.

### Backend (Railway/Render)
1. Create a new service pointing to the GitHub repo.
2. Set the Root Directory to `backend`.
3. Start command: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
4. Deploy.

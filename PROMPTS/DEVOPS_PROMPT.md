# DevOps, Containerization, CI, and Reproducibility Prompt

## Goal

Ship a setup that a reviewer can run and verify quickly.

Primary scoring targets:
- **Containerization**: 2 points (docker-compose runs the full system)
- **CI/CD pipeline**: 1 point (CI runs tests automatically)
- **Reproducibility**: 2 points (clear end-to-end instructions)

Deployment is optional and intentionally out of scope for the 80/20 plan.

---

## Deliverables (Must Exist)

At repo root:
- `docker-compose.yml`
- `.env.example`

Backend:
- `backend/Dockerfile`

Frontend:
- `frontend/Dockerfile` (simple dev container is fine)
- OR a production build container (optional, only if already comfortable)

CI:
- `.github/workflows/ci.yml`

Documentation:
- Top-level `README.md` with an end-to-end run section

---

## Docker Compose Requirements

### Services
1) `backend`
- Expose port `8000:8000`
- Persist SQLite DB to a volume or bind mount
- Must be reachable from frontend via docker network name: `http://backend:8000`

2) `frontend`
- Expose port `5173:5173` (Vite dev server)
- Must call backend using a configurable base URL:
  - inside docker: `http://backend:8000`

### Persistence (SQLite)
- Store SQLite DB file in `/data/app.db` inside backend container
- Map `./backend/data` (or a docker volume) to `/data`

### Environment Variables
- Backend:
  - `DATABASE_URL=sqlite:////data/app.db`
- Frontend:
  - `VITE_API_BASE_URL=http://backend:8000`

Provide `.env.example` with these values.

---

## Minimal `docker-compose.yml` Expectations

- `docker compose up --build` starts both services
- No additional manual steps required after containers are running
- The frontend loads in the browser and can call `/evaluate` successfully

---

## Backend Dockerfile Requirements (Minimal)

- Use a slim Python base image
- Copy backend source
- Install dependencies consistently (use whatever the project uses: uv or pip)
- Start FastAPI via uvicorn:

Example command:
- `uvicorn app.main:app --host 0.0.0.0 --port 8000`

---

## Frontend Dockerfile Requirements (Minimal)

Keep it simple:
- Use Node LTS image
- Install deps
- Run `npm run dev -- --host 0.0.0.0 --port 5173`

No nginx needed unless you want extra polish.

---

## CI Pipeline (Minimal for 1 Point)

### Deliverable
- `.github/workflows/ci.yml`

### Trigger
- On push
- On pull request

### Steps
- Backend:
  - install python deps
  - run `pytest`
- Frontend (optional):
  - run `npm ci`
  - run `npm test` (only if tests exist)

Keep CI fast. No deployment step required for the 80/20 target.

---

## Reproducibility Requirements (README Must Include)

Create a section: **"Run the project end-to-end"**

It must include:

### A) Run with Docker (recommended)
1. `cp .env.example .env`
2. `docker compose up --build`
3. Open frontend (e.g. `http://localhost:5173`)
4. Enter shopping list + location + radius
5. Click Evaluate and confirm you see:
   - ranking results
   - per-store details
   - matched items with product name, quantity/unit, price used

### B) Run locally (without Docker)
Backend:
- install deps
- start FastAPI
- run tests

Frontend:
- install deps
- run dev server

### C) Run tests
- `pytest`
- `npm test` (if present)

### D) Example input (copy-paste)
- Provide one sample shopping list and one sample location/radius
- State what output the reviewer should see (ranking + store details)

---

## Non-Goals (Explicitly Out of Scope)

- No cloud deployment required
- No CD deployment pipeline required
- No Kubernetes

---

## Acceptance Criteria (Reviewer Checklist)

- `docker compose up --build` runs the full system
- Frontend can call backend successfully
- SQLite data persists across container restarts
- `pytest` runs successfully
- README instructions are complete and accurate

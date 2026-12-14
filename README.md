# CampusLink — Full Stack Placement Management Platform

A hackathon-ready full-stack prototype based on the CampusLink requirements: student readiness, skill-gap analysis, recruiter matching, conflict-aware scheduling, offer/joining tracking, notifications, and placement analytics.

## Project structure

```text
CampusLink/
├── frontend/          # React + Vite UI
│   ├── src/
│   │   ├── components/
│   │   ├── pages/
│   │   └── services/
│   ├── package.json
│   └── vite.config.js
├── backend/           # FastAPI REST API
│   ├── app/
│   │   ├── routers/
│   │   └── services/
│   ├── data/demo.json
│   ├── requirements.txt
│   └── run.py
└── README.md
```

## Requirements

- Node.js 18+ (20+ recommended)
- npm 9+
- Python 3.10+

## 1. Start backend

```bash
cd backend
python -m venv .venv
```

Windows:
```bash
.venv\\Scripts\\activate
```

macOS/Linux:
```bash
source .venv/bin/activate
```

Install dependencies:
```bash
pip install -r requirements.txt
```

Run API:
```bash
python run.py
```

Backend: http://127.0.0.1:8000
API docs: http://127.0.0.1:8000/docs

## 2. Start frontend

Open a second terminal:

```bash
cd frontend
npm install
npm run dev
```

Frontend: http://localhost:5173

The Vite development server proxies `/api` to the FastAPI backend.

## Demo login

The prototype uses a simple role selector rather than real authentication.

- Placement Officer
- Student
- Recruiter

Demo data is intentionally simulated. No real company integration is implied.

## Main demo flow

1. Dashboard — placement KPIs and trends
2. Students — readiness and risk indicators
3. Recruiters — companies and active drives
4. Job Drives — create and manage drives
5. AI Matching — candidate ranking with explainable factors
6. Scheduling — conflict detection and suggested slot
7. Offers & Joining — offer/document/joining lifecycle
8. Analytics — placement, salary and skill-gap insights
9. Training & Insights — institutional training recommendations

## API endpoints

- `GET /api/health`
- `GET /api/dashboard`
- `GET /api/students`
- `GET /api/recruiters`
- `GET /api/drives`
- `POST /api/drives`
- `GET /api/drives/{drive_id}/matches`
- `GET /api/schedules/conflicts`
- `POST /api/schedules/check`
- `GET /api/offers`
- `PATCH /api/offers/{offer_id}`
- `GET /api/analytics`
- `GET /api/training-insights`
- `GET /api/notifications`

## Production direction

For a production deployment, replace demo JSON storage with PostgreSQL + pgvector, add JWT/OAuth, object storage for resumes/documents, a background job queue, audit logs, encrypted secrets, role-based access control, and real ML/NLP services. The demo deliberately keeps these dependencies out so it can be run quickly.

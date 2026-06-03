# AI Support Ticket Intelligence Platform

A portfolio-ready, end-to-end AI project for GitHub. It shows backend API development, machine learning, full-stack UI, CSV upload, analytics, and Docker deployment.

## Why this project is valuable

Companies need AI tools that reduce manual customer-support work. This project automatically:

- Classifies support tickets into categories
- Detects sentiment
- Assigns priority
- Summarizes the issue
- Generates a suggested customer reply
- Shows dashboard metrics
- Supports bulk CSV upload

## Tech stack

- FastAPI
- React + Vite
- Scikit-learn TF-IDF + Naive Bayes
- Pandas
- Docker Compose

## Project structure

```text
ai-ticket-intelligence/
  backend/        FastAPI API + ML logic
  frontend/       React dashboard
  data/           Training data and upload template
  docker-compose.yml
```

## Run with Docker

```bash
docker compose up --build
```

Open:

- Frontend: http://localhost:5173
- Backend API: http://localhost:8000
- API docs: http://localhost:8000/docs

## Run locally without Docker

### Backend

```bash
cd backend
python -m venv .venv
.venv\Scripts\activate   # Windows
pip install -r requirements.txt
uvicorn app.main:app --reload
```

### Frontend

```bash
cd frontend
npm install
npm run dev
```

## CSV upload format

Use `data/bulk_upload_template.csv`:

```csv
customer,subject,message
Ananya,Production app down,Our production app is down and users cannot access reports. This is urgent.
```

## API examples

Create ticket:

```bash
curl -X POST http://localhost:8000/api/tickets \
  -H "Content-Type: application/json" \
  -d '{"customer":"Tanuja","subject":"Cannot login","message":"I cannot login after password reset. It is urgent."}'
```

## Future improvements

- Add PostgreSQL storage
- Add authentication
- Add OpenAI/Claude-based reply generation
- Add ticket assignment to agents
- Add email integration
- Deploy backend on Azure App Service and frontend on Azure Static Web Apps

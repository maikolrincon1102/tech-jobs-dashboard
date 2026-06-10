# 🌍 Tech Jobs Dashboard

A professional dashboard to find tech jobs worldwide and decide where to relocate. Built with FastAPI + React + Leaflet maps.

## Features

✅ **Global Job Aggregation** - Data from Adzuna, Jooble, Arbeitnow, Himalayas  
✅ **Interactive Maps** - Visualize jobs by location  
✅ **Smart Filtering** - Filter by tech stack, country, salary, remote status  
✅ **Country Analytics** - Compare job opportunities and salaries across countries  
✅ **Real-time Data** - Sync with APIs to get latest jobs  

## Tech Stack

### Backend
- **FastAPI** - Modern Python API framework
- **SQLAlchemy** - ORM for database
- **MySQL** - Database
- **Python 3.10+**

### Frontend
- **React 18** - UI library
- **Vite** - Build tool
- **Leaflet.js** - Interactive maps
- **Zustand** - State management

## Setup Instructions

### Prerequisites
- Python 3.10+
- Node.js 18+
- MySQL 8.0+
- Git

### 1. Clone & Setup Project

```bash
cd tech-jobs-dashboard
```

### 2. Backend Setup

```bash
cd backend

# Create virtual environment
python -m venv venv

# Activate (Windows)
venv\Scripts\activate
# Or on Mac/Linux
source venv/bin/activate

# Copy and edit .env file
cp .env.example .env
# Edit .env with your MySQL credentials and API keys

# Install dependencies
pip install -r requirements.txt

# Run server
python -m uvicorn app.main:app --reload
```

Backend will be available at: http://localhost:8000
Swagger docs at: http://localhost:8000/docs

### 3. Frontend Setup

```bash
cd ../frontend

# Install dependencies
npm install

# Create .env.local (optional, for custom API URL)
echo "VITE_API_BASE=http://localhost:8000/api" > .env.local

# Run dev server
npm run dev
```

Frontend will be available at: http://localhost:5173

### 4. Get API Keys (Optional)

For real job data, get free API keys from:

- **Adzuna**: https://www.adzuna.com/api
- **Jooble**: https://jooble.org/api
- **Arbeitnow**: No API key needed (public API)
- **Himalayas**: No API key needed (web scraping)

Add them to `.env` file:

```
ADZUNA_API_ID=your_id
ADZUNA_API_KEY=your_key
JOOBLE_API_KEY=your_key
```

## API Endpoints

```
GET /api/jobs
  Query params: limit, offset, country, stack, remote, salary_min

GET /api/stats
  Returns: total_jobs, by_country, by_stack, avg_salary, remote_jobs

GET /api/countries
  Returns: list of countries with job stats

POST /api/jobs/sync
  Syncs all API sources and saves to database
```

## File Structure

```
tech-jobs-dashboard/
├── backend/
│   ├── app/
│   │   ├── api/
│   │   ├── models/
│   │   ├── services/
│   │   ├── config.py
│   │   └── main.py
│   ├── requirements.txt
│   └── .env.example
│
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   ├── services/
│   │   ├── styles/
│   │   ├── App.jsx
│   │   └── main.jsx
│   ├── package.json
│   └── vite.config.js
│
├── README.md
└── .gitignore
```

## Development

### Testing Backend

1. Start backend: `python -m uvicorn app.main:app --reload`
2. Go to http://localhost:8000/docs
3. Try GET /api/jobs
4. Click "POST /api/jobs/sync" to fetch real data

### Testing Frontend

1. Start frontend: `npm run dev`
2. Open http://localhost:5173
3. Click "Sync Latest Jobs" button
4. View jobs on map and filter

## Roadmap (Phases)

**Phase 1** ✅ MVP - Map + Filters + Basic APIs  
**Phase 2** 📊 Analytics - Salary trends, demand forecasting  
**Phase 3** 👤 User Accounts - Save preferences, bookmarks  
**Phase 4** 🤖 AI - Job recommendations, visa requirements prediction  
**Phase 5** 💰 SaaS - Monetization, premium features  

## Contributing

This is a personal project. Feel free to fork and adapt!

## License

MIT

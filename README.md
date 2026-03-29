# Smart Energy Consumption Forecasting & Optimization System

A full-stack web application designed to forecast energy demand, optimize consumption, and provide sustainability insights.

## Backend Options

This project provides two backend implementations:

### 1. Node.js (Express) - Default
The default backend used for the AI Studio live preview.
- **Location**: `server.ts`
- **Run**: `npm run dev`

### 2. Python (Django) - Alternative
A complete Django REST Framework implementation.
- **Location**: `/backend_django`
- **Setup**:
  ```bash
  npm run setup:django
  cd backend_django
  python manage.py migrate
  ```
- **Run with Frontend**:
  ```bash
  npm run dev:full
  ```
  This command uses `concurrently` to start both the Node.js frontend server (on port 3000) and the Django backend (on port 8000). The frontend automatically proxies `/api` requests to the Django backend.

## Features

- **Energy Forecasting**: 48-hour predictive analysis using time-series simulation.
- **Optimization Engine**: Personalized recommendations to shift usage to off-peak hours.
- **Modern Dashboard**: Clean, responsive UI with real-time stats and interactive charts.
- **Data Management**: Upload CSV datasets to refine insights.
- **Sustainability Tracking**: Monitor CO2 reduction and efficiency scores.

## Tech Stack

- **Frontend**: React 19, Vite, Tailwind CSS, Recharts, Framer Motion, Lucide Icons.
- **Backend**: Node.js, Express, JWT Authentication, Multer.
- **Database**: In-memory storage (simulated for demo).

## Setup Instructions

1. **Install Dependencies**:
   ```bash
   npm install
   ```

2. **Environment Variables**:
   Create a `.env` file (or use the provided `.env.example` in AI Studio) with:
   - `GEMINI_API_KEY`: Your Gemini API key.
   - `JWT_SECRET`: A secure string for token signing.

3. **Run Development Server**:
   ```bash
   npm run dev
   ```
   The application will be available at `http://localhost:3000`.

4. **Usage**:
   - **Sign Up**: Create a new account.
   - **Dashboard**: View current consumption and weekly trends.
   - **Forecast**: See predicted usage for the next 48 hours.
   - **Optimize**: Get tips on saving energy and reducing costs.
   - **Upload**: Use `sample_energy_data.csv` to test the upload feature.

## Project Structure

- `server.ts`: Express backend with API routes and Vite middleware.
- `src/App.tsx`: Main React entry point with routing and layout.
- `src/pages/`: Individual page components (Dashboard, Forecast, etc.).
- `src/services/api.ts`: Axios configuration for API calls.
- `sample_energy_data.csv`: Example dataset for testing.

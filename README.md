# Pro Kinetics Intelligence Hub

A full-stack web application providing international trade and shipping insights to customers. Built with Django REST Framework (backend) and React TypeScript (frontend).

## Features

- **User Authentication**: JWT-based authentication with role-based access
- **Dashboard**: Overview of recent alerts, bunker prices, and tariff updates
- **Data Browsing**: Browse and search through:
  - Tariff Updates
  - FTA Agreements
  - Bunker Prices
  - Market Statistics
  - Trade Alerts
- **Admin Panel**: Django admin interface for data management
- **Responsive Design**: Mobile-friendly interface using Tailwind CSS

## Tech Stack

### Backend
- Django 4.2
- Django REST Framework
- JWT Authentication (djangorestframework-simplejwt)
- SQLite (development) / PostgreSQL-ready
- Celery for background tasks
- Redis for Celery broker

### Frontend
- React 18 with TypeScript
- Redux Toolkit for state management
- Tailwind CSS for styling
- Axios for API calls
- React Router v6

## Project Structure

```
PK_Tradelens_IQ/
├── backend/
│   ├── prokinetics/         # Django project settings
│   ├── trade_intelligence/  # Main Django app
│   ├── manage.py
│   ├── requirements.txt
│   └── .env.sample
├── frontend/
│   ├── src/
│   │   ├── components/     # Reusable components
│   │   ├── features/       # Redux slices
│   │   ├── pages/          # Page components
│   │   ├── services/       # API services
│   │   ├── store/          # Redux store
│   │   └── types/          # TypeScript types
│   ├── package.json
│   └── tailwind.config.js
└── README.md
```

## Getting Started

### Prerequisites
- Python 3.8+
- Node.js 16+
- Redis (for Celery)

### Backend Setup

1. Navigate to the backend directory:
   ```bash
   cd backend
   ```

2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Create a `.env` file based on `.env.sample`:
   ```bash
   cp .env.sample .env
   ```

5. Run migrations:
   ```bash
   python manage.py migrate
   ```

6. Create a superuser:
   ```bash
   python manage.py createsuperuser
   ```

7. Run the development server:
   ```bash
   python manage.py runserver
   ```

The backend will be available at `http://localhost:8000`

### Frontend Setup

1. Navigate to the frontend directory:
   ```bash
   cd frontend
   ```

2. Install dependencies:
   ```bash
   npm install
   ```

3. Start the development server:
   ```bash
   npm start
   ```

The frontend will be available at `http://localhost:3000`

## API Endpoints

- `/api/auth/register/` - User registration
- `/api/auth/login/` - User login (returns JWT tokens)
- `/api/auth/refresh/` - Refresh JWT token
- `/api/tariffs/` - Tariff updates (GET)
- `/api/fta/` - FTA agreements (GET)
- `/api/bunker/` - Bunker prices (GET)
- `/api/bunker/latest_prices/` - Latest bunker prices by port
- `/api/market/` - Market statistics (GET)
- `/api/alerts/` - Trade alerts (GET)
- `/api/alerts/recent/` - Recent alerts
- `/api/profile/` - User profile (GET/PUT)

All endpoints except auth endpoints require authentication via JWT token.

## Sample Data

To add sample data, use the Django admin interface at `http://localhost:8000/admin/`

## Running Tests

### Backend Tests
```bash
cd backend
python manage.py test
```

### Frontend Tests
```bash
cd frontend
npm test
```

## Environment Variables

### Backend (.env)
- `SECRET_KEY` - Django secret key
- `DEBUG` - Debug mode (True/False)
- `ALLOWED_HOSTS` - Comma-separated list of allowed hosts
- `CORS_ALLOWED_ORIGINS` - Comma-separated list of allowed CORS origins
- `CELERY_BROKER_URL` - Redis URL for Celery
- `CELERY_RESULT_BACKEND` - Redis URL for Celery results

### Frontend
- `REACT_APP_API_URL` - Backend API URL (defaults to http://localhost:8000/api)

## Next Features to Build

1. **Advanced Search & Filters**
   - Multi-field search across all data types
   - Date range filters
   - Export functionality (CSV, PDF)

2. **User Preferences & Watchlists**
   - Save search preferences
   - Create watchlists for specific countries/products
   - Email notifications for watchlist updates

3. **Data Visualization**
   - Charts for bunker price trends
   - Trade flow visualizations
   - Market statistics dashboards

4. **Automated Data Import**
   - Celery tasks for periodic data updates
   - Integration with external APIs

5. **Mobile App**
   - React Native version for iOS/Android

## Recommended APIs for Data Population

- **WTO (World Trade Organization)** - Tariff and trade agreement data
- **UNCTAD** - Trade statistics and market data
- **Ship & Bunker** - Bunker price data
- **Marine Bunker Exchange** - Real-time bunker prices
- **Trade Map (ITC)** - International trade statistics
- **Freightos** - Freight rate data
- **Lloyd's List Intelligence** - Shipping and maritime data

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

This project is proprietary software for Pro Kinetics.

## Support

For support, email support@prokinetics.com or raise an issue in the project repository.
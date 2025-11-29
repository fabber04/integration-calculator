# Actuarial Interactions Calculator

A professional web-based actuarial calculator for modeling risk and financial outcomes.

## Features

- **Discount Factor Calculator**: Calculate present value discount factors
- **Present Value Calculator**: Calculate present value of future payments
- **Annuity Factor Calculator**: Calculate present value of annuities
- **Modern Web UI**: Professional, responsive interface
- **RESTful API**: FastAPI backend with automatic documentation

## Installation

### Quick Setup (Linux/Mac)
```bash
./setup.sh
source venv/bin/activate
```

### Manual Setup

1. **Create virtual environment:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

2. **Install dependencies:**
   ```bash
   pip install --upgrade pip
   pip install -r requirements.txt
   ```

**Note:** On Kali Linux or systems with externally-managed Python environments, you must use a virtual environment.

## Running the Application

### Option 1: Using the run script
```bash
python run_server.py
```

### Option 2: Using uvicorn directly
```bash
uvicorn actuarial_calculator.api.main:app --reload --host 0.0.0.0 --port 8000
```

### Option 3: Using Python module
```bash
python -m uvicorn actuarial_calculator.api.main:app --reload
```

## Access the Application

- **Web UI**: http://localhost:8000
- **API Documentation**: http://localhost:8000/docs
- **Alternative API Docs**: http://localhost:8000/redoc

## Project Structure

```
actuarial_calculator/
├── __init__.py
├── core/
│   ├── __init__.py
│   └── discounting.py      # Core calculation functions
├── api/
│   ├── __init__.py
│   ├── main.py            # FastAPI application
│   └── static/
│       ├── index.html     # Web UI
│       ├── styles.css    # Styling
│       └── script.js     # Frontend logic
└── tests/
    └── test_discounting.py
```

## API Endpoints

### POST `/api/calculate/discount-factor`
Calculate discount factor.

**Request:**
```json
{
  "interest_rate": 0.05,
  "years": 10
}
```

**Response:**
```json
{
  "result": 0.613913,
  "message": "Discount factor for 5.0% over 10 years",
  "inputs": {
    "interest_rate": 0.05,
    "years": 10
  }
}
```

### POST `/api/calculate/present-value`
Calculate present value of future payment.

**Request:**
```json
{
  "future_value": 100000,
  "interest_rate": 0.05,
  "years": 10
}
```

### POST `/api/calculate/annuity-factor`
Calculate annuity factor.

**Request:**
```json
{
  "interest_rate": 0.05,
  "years": 10
}
```

## Development

### Running Tests
```bash
pytest tests/
```

### Code Style
The project follows PEP 8 style guidelines.

## License

MIT License


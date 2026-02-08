# Calculator API

A modern, safe calculator API built with FastAPI that evaluates mathematical expressions using AST parsing.

## Features

- 🔒 **Safe Expression Evaluation** - No `eval()`, uses Abstract Syntax Tree parsing
- 🧮 **Rich Math Support** - All math functions (sin, cos, sqrt, log, etc.) and constants (pi, e, tau)
- 🎨 **Modern Web UI** - Clean, dark-themed calculator interface
- 🚀 **Production-Ready** - CORS support, health checks, structured logging
- 📝 **Type-Safe** - Full Pydantic validation and type hints
- ⚙️ **Configurable** - Environment-based configuration

## Quick Start

### Installation

```bash
# Install dependencies
pip install -r requirements.txt
```

### Running the Application

```bash
# Run with Python
python -m app.main

# Or with uvicorn directly
uvicorn app.main:app --reload
```

The application will start on http://127.0.0.1:8000

### Usage

**Web UI**: Open http://127.0.0.1:8000 in your browser

**API Endpoint**: POST to `/api/calc`

```bash
curl -X POST http://127.0.0.1:8000/api/calc \
  -H "Content-Type: application/json" \
  -d '{"expr": "2+2"}'
# Response: {"result": 4}
```

**API Documentation**: http://127.0.0.1:8000/api/docs

## Project Structure

```
calculator-app/
├── app/
│   ├── __init__.py          # FastAPI app factory
│   ├── main.py              # Application entry point
│   ├── config.py            # Configuration management
│   ├── models/
│   │   └── schemas.py       # Pydantic models
│   ├── api/
│   │   └── routes.py        # API endpoints
│   ├── core/
│   │   ├── evaluator.py     # Safe calculator logic
│   │   └── exceptions.py    # Custom exceptions
│   └── utils/
│       └── logging.py       # Logging configuration
├── static/                  # Web UI files
│   ├── index.html
│   ├── app.js
│   └── style.css
├── requirements.txt         # Python dependencies
└── .env.example            # Environment variables template

```

## Configuration

Create a `.env` file (see `.env.example`) to customize:

```bash
APP_TITLE=Calculator API
APP_VERSION=2.0.0
HOST=127.0.0.1
PORT=8000
RELOAD=true
LOG_LEVEL=INFO
DEBUG=true
```

## Supported Operations

### Basic Operators
- Addition: `2 + 2`
- Subtraction: `10 - 5`
- Multiplication: `3 * 4`
- Division: `15 / 3`
- Power: `2 ** 8`
- Modulo: `17 % 5`
- Floor Division: `17 // 5`

### Math Functions
- Trigonometry: `sin(pi/2)`, `cos(0)`, `tan(pi/4)`
- Roots: `sqrt(16)`, `cbrt(27)`
- Logarithms: `log(100)`, `log10(1000)`, `log2(8)`
- And many more from the `math` module

### Constants
- `pi`, `e`, `tau`, `inf`, `nan`

### Examples
```
2 + 2                    → 4
sin(pi/2)               → 1.0
sqrt(16) + 2**3         → 12.0
log10(1000)             → 3.0
(5 + 3) * 2             → 16
```

## API Endpoints

- `GET /` - Serve web UI
- `POST /api/calc` - Calculate expression
- `GET /health` - Health check
- `GET /api/docs` - Interactive API documentation
- `GET /api/redoc` - Alternative API documentation

## Development

The application uses:
- **FastAPI** - Modern, fast web framework
- **Pydantic** - Data validation and settings
- **Uvicorn** - ASGI server
- **AST** - Safe expression parsing

## Security

The calculator uses AST parsing instead of `eval()` to prevent code execution. Only numeric constants, mathematical operators, and whitelisted math functions are allowed.

## License

Open source - feel free to use and modify.

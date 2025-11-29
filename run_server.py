"""
Run the Actuarial Calculator web server.

Usage:
    python run_server.py

Or with uvicorn directly:
    uvicorn actuarial_calculator.api.main:app --reload --host 0.0.0.0 --port 8000
"""

import uvicorn

if __name__ == "__main__":
    # Use import string format for reload to work properly
    uvicorn.run(
        "actuarial_calculator.api.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,  # Auto-reload on code changes
        log_level="info"
    )


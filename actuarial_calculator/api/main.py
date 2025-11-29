"""
FastAPI application for Actuarial Calculator web interface.
"""

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse, FileResponse
from pydantic import BaseModel, Field
from typing import Optional
import os
from pathlib import Path

from actuarial_calculator.core.discounting import (
    calculate_discount_factor,
    calculate_present_value,
    calculate_annuity_factor,
)

# Get the directory where this file is located
BASE_DIR = Path(__file__).parent
STATIC_DIR = BASE_DIR / "static"

app = FastAPI(
    title="Actuarial Interactions Calculator",
    description="Professional actuarial calculator for risk and financial modeling",
    version="0.1.0",
)


# Request/Response Models
class DiscountFactorRequest(BaseModel):
    """Request model for discount factor calculation."""
    interest_rate: float = Field(..., ge=0, le=1, description="Interest rate as decimal (e.g., 0.05 for 5%)")
    years: int = Field(..., ge=0, description="Number of years")


class PresentValueRequest(BaseModel):
    """Request model for present value calculation."""
    future_value: float = Field(..., ge=0, description="Future value amount")
    interest_rate: float = Field(..., ge=0, le=1, description="Interest rate as decimal")
    years: int = Field(..., ge=0, description="Number of years")


class AnnuityFactorRequest(BaseModel):
    """Request model for annuity factor calculation."""
    interest_rate: float = Field(..., ge=0, le=1, description="Interest rate as decimal")
    years: int = Field(..., ge=0, description="Number of years")


class CalculationResponse(BaseModel):
    """Response model for calculations."""
    result: float
    message: str
    inputs: dict


# API Endpoints
@app.get("/", response_class=HTMLResponse)
async def root():
    """Serve the main HTML page."""
    html_file = STATIC_DIR / "index.html"
    with open(html_file, "r") as f:
        return HTMLResponse(content=f.read())


@app.get("/static/{filename}")
async def serve_static(filename: str):
    """Serve static files."""
    file_path = STATIC_DIR / filename
    if file_path.exists():
        return FileResponse(file_path)
    return {"error": "File not found"}


@app.post("/api/calculate/discount-factor", response_model=CalculationResponse)
async def calculate_discount_factor_api(request: DiscountFactorRequest):
    """
    Calculate discount factor.
    
    Formula: 1 / (1 + r)^n
    """
    try:
        result = calculate_discount_factor(request.interest_rate, request.years)
        return CalculationResponse(
            result=round(result, 6),
            message=f"Discount factor for {request.interest_rate*100}% over {request.years} years",
            inputs={
                "interest_rate": request.interest_rate,
                "years": request.years
            }
        )
    except Exception as e:
        raise ValueError(f"Calculation error: {str(e)}")


@app.post("/api/calculate/present-value", response_model=CalculationResponse)
async def calculate_present_value_api(request: PresentValueRequest):
    """
    Calculate present value of a future payment.
    
    Formula: PV = FV / (1 + r)^n
    """
    try:
        result = calculate_present_value(
            request.future_value,
            request.interest_rate,
            request.years
        )
        return CalculationResponse(
            result=round(result, 2),
            message=f"Present value of ${request.future_value:,.2f} at {request.interest_rate*100}% over {request.years} years",
            inputs={
                "future_value": request.future_value,
                "interest_rate": request.interest_rate,
                "years": request.years
            }
        )
    except Exception as e:
        raise ValueError(f"Calculation error: {str(e)}")


@app.post("/api/calculate/annuity-factor", response_model=CalculationResponse)
async def calculate_annuity_factor_api(request: AnnuityFactorRequest):
    """
    Calculate annuity factor.
    
    Formula: (1 - (1 + r)^(-n)) / r
    """
    try:
        result = calculate_annuity_factor(request.interest_rate, request.years)
        return CalculationResponse(
            result=round(result, 4),
            message=f"Annuity factor for {request.interest_rate*100}% over {request.years} years",
            inputs={
                "interest_rate": request.interest_rate,
                "years": request.years
            }
        )
    except Exception as e:
        raise ValueError(f"Calculation error: {str(e)}")


@app.get("/api/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy", "service": "Actuarial Calculator"}


# Mount static files
app.mount("/static", StaticFiles(directory=str(STATIC_DIR)), name="static")


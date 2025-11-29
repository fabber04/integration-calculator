"""
Actuarial Interactions Calculator

A sophisticated calculator for modeling risk and financial outcomes
in actuarial science.
"""

__version__ = "0.1.0"
__author__ = "Your Name"

from actuarial_calculator.core.discounting import (
    calculate_discount_factor,
    calculate_present_value,
    calculate_annuity_factor,
)

__all__ = [
    "calculate_discount_factor",
    "calculate_present_value",
    "calculate_annuity_factor",
]


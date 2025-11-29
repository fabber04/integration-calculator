"""
Discount Factor Calculations

This module handles time value of money calculations, specifically
calculating present value discount factors.
"""


def calculate_discount_factor(interest_rate: float, years: int) -> float:
    """
    Calculate the present value discount factor.
    
    The discount factor represents how much a future payment is worth today.
    Formula: 1 / (1 + r)^n
    
    Where:
        r = interest rate (as decimal, e.g., 0.05 for 5%)
        n = number of years
    
    Args:
        interest_rate: Annual interest rate as a decimal (e.g., 0.05 for 5%)
        years: Number of years in the future
    
    Returns:
        Discount factor (a value between 0 and 1)
    
    Examples:
        >>> calculate_discount_factor(0.05, 10)
        0.6139132535407591
        
        >>> calculate_discount_factor(0.05, 1)
        0.9523809523809523
    """
    if interest_rate < 0:
        raise ValueError("Interest rate cannot be negative")
    if years < 0:
        raise ValueError("Years cannot be negative")
    
    return 1 / ((1 + interest_rate) ** years)


def calculate_present_value(future_value: float, interest_rate: float, years: int) -> float:
    """
    Calculate the present value of a future payment.
    
    This is a convenience function that combines discount factor calculation
    with the future value to get the present value.
    
    Formula: PV = FV / (1 + r)^n
    
    Args:
        future_value: The amount to be received in the future
        interest_rate: Annual interest rate as a decimal
        years: Number of years until payment
    
    Returns:
        Present value of the future payment
    
    Examples:
        >>> calculate_present_value(1000, 0.05, 10)
        613.9132535407591
    """
    discount_factor = calculate_discount_factor(interest_rate, years)
    return future_value * discount_factor


def calculate_annuity_factor(interest_rate: float, years: int) -> float:
    """
    Calculate the present value of an annuity factor.
    
    This calculates the present value of $1 received at the end of each year
    for n years.
    
    Formula: (1 - (1 + r)^(-n)) / r
    
    Args:
        interest_rate: Annual interest rate as a decimal
        years: Number of years
    
    Returns:
        Annuity factor
    
    Examples:
        >>> round(calculate_annuity_factor(0.05, 10), 2)
        7.72
    """
    if interest_rate == 0:
        return years
    
    if interest_rate < 0:
        raise ValueError("Interest rate cannot be negative")
    if years < 0:
        raise ValueError("Years cannot be negative")
    
    return (1 - (1 + interest_rate) ** (-years)) / interest_rate


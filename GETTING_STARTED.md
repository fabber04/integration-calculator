# Getting Started with Actuarial Interactions Calculator

## Overview

This project is an actuarial calculator that models risk and financial outcomes. Based on the PDF requirements, you'll build a tool that calculates actuarial present values (APV) for life insurance policies and other actuarial calculations.

## Core Concept

The fundamental formula you'll implement:

```
APV = (Sum Insured) × (Probability of Event) × (Discount Factor)
```

Where:
- **Sum Insured**: The amount paid out (e.g., $100,000)
- **Probability of Event**: Likelihood of the event occurring (e.g., death probability)
- **Discount Factor**: Present value factor based on interest rate and time

## Step-by-Step Implementation Guide

### Phase 1: Project Setup

1. **Initialize Python Project**
   ```bash
   # Create virtual environment
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   
   # Install basic dependencies
   pip install pandas numpy scipy
   ```

2. **Create Project Structure**
   ```
   actuarial_calculator/
   ├── __init__.py
   ├── core/
   │   ├── __init__.py
   │   ├── calculations.py      # Main calculation functions
   │   ├── discounting.py        # Time value of money functions
   │   └── mortality.py         # Mortality table and probability functions
   ├── models/
   │   ├── __init__.py
   │   └── policy.py            # Policy data models
   └── utils/
       ├── __init__.py
       └── validators.py         # Input validation
   ```

3. **Initialize Git Repository**
   ```bash
   git init
   git add .
   git commit -m "Initial project setup"
   ```

### Phase 2: Core Calculations

#### Step 1: Discount Factor Calculation

Start with the simplest function - calculating discount factors.

**File: `actuarial_calculator/core/discounting.py`**

```python
def calculate_discount_factor(interest_rate: float, years: int) -> float:
    """
    Calculate the present value discount factor.
    
    Formula: 1 / (1 + r)^n
    
    Args:
        interest_rate: Annual interest rate (e.g., 0.05 for 5%)
        years: Number of years in the future
    
    Returns:
        Discount factor (e.g., 0.6139 for 5% over 10 years)
    """
    pass  # Your implementation here
```

**Test it:**
- Input: interest_rate=0.05, years=10
- Expected: ≈ 0.6139

#### Step 2: Mortality Probability

**File: `actuarial_calculator/core/mortality.py`**

You'll need to:
1. Create or import a mortality table
2. Look up probability of death for given age/gender

```python
def get_mortality_probability(age: int, gender: str, years: int) -> float:
    """
    Get probability of death within specified years.
    
    Args:
        age: Current age
        gender: 'Male' or 'Female'
        years: Number of years ahead
    
    Returns:
        Probability of death (e.g., 0.015 for 1.5%)
    """
    pass  # Your implementation here
```

**For now, you can:**
- Use a simple lookup table (hardcoded dictionary)
- Or use a simplified formula
- Later, you can integrate real mortality tables

**Simple example data:**
```python
# Simplified mortality rates (per 1000)
MORTALITY_TABLE = {
    'Male': {
        35: 1.5,  # 1.5 per 1000 = 0.0015
        36: 1.6,
        # ... more ages
    },
    'Female': {
        35: 0.9,
        36: 1.0,
        # ... more ages
    }
}
```

#### Step 3: Actuarial Present Value (APV)

**File: `actuarial_calculator/core/calculations.py`**

```python
def calculate_apv(
    sum_insured: float,
    age: int,
    gender: str,
    policy_term: int,
    interest_rate: float
) -> float:
    """
    Calculate Actuarial Present Value for a life insurance policy.
    
    This is the core calculation from the PDF example.
    
    Args:
        sum_insured: Amount to be paid out (e.g., 100000)
        age: Current age of insured
        gender: 'Male' or 'Female'
        policy_term: Policy term in years
        interest_rate: Annual discount rate (e.g., 0.05 for 5%)
    
    Returns:
        Actuarial Present Value (pure risk premium)
    """
    # 1. Get mortality probability
    # 2. Calculate discount factor
    # 3. Multiply: sum_insured × probability × discount_factor
    pass  # Your implementation here
```

**Example from PDF:**
- Age: 35, Male
- Sum Insured: $100,000
- Term: 10 years
- Interest: 5%
- Expected APV: ≈ $920.85

### Phase 3: Data Models

**File: `actuarial_calculator/models/policy.py`**

Create a Policy class to hold policy information:

```python
from dataclasses import dataclass

@dataclass
class Policy:
    """Represents an insurance policy."""
    age: int
    gender: str
    sum_insured: float
    policy_term: int
    interest_rate: float
    
    def validate(self) -> bool:
        """Validate policy parameters."""
        pass
```

### Phase 4: Testing

Create test files as you go:

**File: `tests/test_discounting.py`**

```python
import pytest
from actuarial_calculator.core.discounting import calculate_discount_factor

def test_discount_factor():
    result = calculate_discount_factor(0.05, 10)
    assert abs(result - 0.6139) < 0.01
```

### Phase 5: Advanced Features (Later)

Once basics work, add:
1. **Multi-year calculations**: Sum APV for each year of policy
2. **Survival probabilities**: More accurate mortality modeling
3. **Expense loading**: Add expenses and profit margins
4. **Sensitivity analysis**: Test different scenarios
5. **Data visualization**: Plot results
6. **Web interface**: FastAPI or Flask API

## Implementation Order

1. ✅ **Week 1**: Discount factor calculation + basic tests
2. ✅ **Week 2**: Mortality table + probability lookup
3. ✅ **Week 3**: APV calculation (single year)
4. ✅ **Week 4**: Multi-year APV calculation
5. ✅ **Week 5**: Input validation + error handling
6. ✅ **Week 6**: CLI interface
7. ✅ **Week 7+**: Advanced features

## Key Python Concepts You'll Use

1. **Functions**: Core calculation logic
2. **Type Hints**: `def func(param: float) -> float:`
3. **Docstrings**: Document your functions
4. **Dictionaries**: Mortality tables
5. **List Comprehensions**: Multi-year calculations
6. **NumPy**: For numerical operations (optional but helpful)
7. **Pandas**: If working with large mortality tables (later)

## Example: Complete Basic Implementation

Here's a minimal working example to get you started:

```python
# actuarial_calculator/core/discounting.py
def calculate_discount_factor(interest_rate: float, years: int) -> float:
    """Calculate discount factor: 1 / (1 + r)^n"""
    return 1 / ((1 + interest_rate) ** years)

# actuarial_calculator/core/mortality.py
SIMPLE_MORTALITY = {
    'Male': {35: 0.015},  # 1.5% probability
    'Female': {35: 0.009}
}

def get_mortality_probability(age: int, gender: str, years: int) -> float:
    """Get mortality probability (simplified)"""
    return SIMPLE_MORTALITY.get(gender, {}).get(age, 0.01)

# actuarial_calculator/core/calculations.py
from .discounting import calculate_discount_factor
from .mortality import get_mortality_probability

def calculate_apv(sum_insured: float, age: int, gender: str, 
                  policy_term: int, interest_rate: float) -> float:
    """Calculate Actuarial Present Value"""
    prob = get_mortality_probability(age, gender, policy_term)
    discount = calculate_discount_factor(interest_rate, policy_term)
    return sum_insured * prob * discount
```

## Next Steps

1. **Set up your environment** (virtual env, install packages)
2. **Create the folder structure**
3. **Start with `discounting.py`** - it's the simplest
4. **Write a test** to verify it works
5. **Move to mortality.py** - add a simple lookup table
6. **Implement APV calculation**
7. **Test with the PDF example** (should get ~$920.85)

## Resources

- **Python Documentation**: https://docs.python.org/3/
- **NumPy**: https://numpy.org/doc/
- **Pandas**: https://pandas.pydata.org/docs/
- **Actuarial Science**: Research mortality tables (CSO, SOA tables)

## Questions to Consider

1. How will you handle different mortality tables?
2. Should you support multiple interest rate scenarios?
3. How will you validate user inputs?
4. Do you want a CLI, web interface, or both?
5. How will you handle multi-year policies (summing each year)?

## Tips

- **Start simple**: Get one calculation working first
- **Test as you go**: Write tests for each function
- **Use type hints**: They help catch errors early
- **Document everything**: Future you will thank you
- **Version control**: Commit often with clear messages
- **Refactor later**: Get it working, then make it better

Good luck! Start with the discount factor - it's the easiest win! 🚀


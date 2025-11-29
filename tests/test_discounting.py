"""
Tests for discount factor calculations.
"""

import pytest
from actuarial_calculator.core.discounting import (
    calculate_discount_factor,
    calculate_present_value,
    calculate_annuity_factor,
)


class TestDiscountFactor:
    """Test cases for calculate_discount_factor function."""
    
    def test_basic_discount_factor(self):
        """Test basic discount factor calculation from PDF example."""
        # From PDF: Discount Factor = 1 / (1.05)^10 ≈ 0.6139
        result = calculate_discount_factor(0.05, 10)
        assert abs(result - 0.6139) < 0.01
    
    def test_one_year_discount(self):
        """Test discount factor for one year."""
        result = calculate_discount_factor(0.05, 1)
        expected = 1 / 1.05
        assert abs(result - expected) < 0.0001
    
    def test_zero_years(self):
        """Test that discount factor for 0 years is 1.0."""
        result = calculate_discount_factor(0.05, 0)
        assert result == 1.0
    
    def test_zero_interest_rate(self):
        """Test discount factor with zero interest rate."""
        result = calculate_discount_factor(0.0, 10)
        assert result == 1.0
    
    def test_negative_interest_rate_raises_error(self):
        """Test that negative interest rate raises ValueError."""
        with pytest.raises(ValueError, match="cannot be negative"):
            calculate_discount_factor(-0.05, 10)
    
    def test_negative_years_raises_error(self):
        """Test that negative years raises ValueError."""
        with pytest.raises(ValueError, match="cannot be negative"):
            calculate_discount_factor(0.05, -5)
    
    def test_high_interest_rate(self):
        """Test discount factor with high interest rate."""
        result = calculate_discount_factor(0.10, 10)
        # Should be less than 0.4 (higher rate = lower present value)
        assert result < 0.4
        assert result > 0.3


class TestPresentValue:
    """Test cases for calculate_present_value function."""
    
    def test_basic_present_value(self):
        """Test basic present value calculation."""
        result = calculate_present_value(1000, 0.05, 10)
        expected = 1000 * (1 / (1.05 ** 10))
        assert abs(result - expected) < 0.01
    
    def test_present_value_zero_years(self):
        """Test present value with zero years (should equal future value)."""
        result = calculate_present_value(1000, 0.05, 0)
        assert result == 1000.0


class TestAnnuityFactor:
    """Test cases for calculate_annuity_factor function."""
    
    def test_basic_annuity_factor(self):
        """Test basic annuity factor calculation."""
        result = calculate_annuity_factor(0.05, 10)
        # Standard annuity factor for 5% over 10 years is approximately 7.72
        assert abs(result - 7.72) < 0.01
    
    def test_annuity_factor_zero_interest(self):
        """Test annuity factor with zero interest rate."""
        result = calculate_annuity_factor(0.0, 10)
        assert result == 10.0
    
    def test_annuity_factor_one_year(self):
        """Test annuity factor for one year."""
        result = calculate_annuity_factor(0.05, 1)
        expected = 1 / 1.05
        assert abs(result - expected) < 0.0001


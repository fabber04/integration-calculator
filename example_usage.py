"""
Example usage of the discount factor calculator.

This demonstrates how to use the discounting functions.
"""

from actuarial_calculator.core.discounting import (
    calculate_discount_factor,
    calculate_present_value,
    calculate_annuity_factor,
)


def main():
    """Run example calculations."""
    print("=" * 60)
    print("Discount Factor Calculator Examples")
    print("=" * 60)
    
    # Example 1: From the PDF
    print("\nExample 1: PDF Example")
    print("-" * 60)
    interest_rate = 0.05  # 5%
    years = 10
    discount = calculate_discount_factor(interest_rate, years)
    print(f"Interest Rate: {interest_rate * 100}%")
    print(f"Years: {years}")
    print(f"Discount Factor: {discount:.4f}")
    print(f"Expected (from PDF): 0.6139")
    print(f"Match: {'✓' if abs(discount - 0.6139) < 0.01 else '✗'}")
    
    # Example 2: Present Value
    print("\nExample 2: Present Value Calculation")
    print("-" * 60)
    future_value = 100000
    pv = calculate_present_value(future_value, interest_rate, years)
    print(f"Future Value: ${future_value:,.2f}")
    print(f"Interest Rate: {interest_rate * 100}%")
    print(f"Years: {years}")
    print(f"Present Value: ${pv:,.2f}")
    
    # Example 3: Different scenarios
    print("\nExample 3: Different Interest Rates")
    print("-" * 60)
    rates = [0.03, 0.05, 0.07, 0.10]
    for rate in rates:
        df = calculate_discount_factor(rate, 10)
        print(f"Rate: {rate*100:>3}% → Discount Factor: {df:.4f}")
    
    # Example 4: Annuity Factor
    print("\nExample 4: Annuity Factor")
    print("-" * 60)
    annuity = calculate_annuity_factor(0.05, 10)
    print(f"Interest Rate: 5%")
    print(f"Years: 10")
    print(f"Annuity Factor: {annuity:.2f}")
    print(f"This means $1 per year for 10 years = ${annuity:.2f} today")
    
    print("\n" + "=" * 60)


if __name__ == "__main__":
    main()


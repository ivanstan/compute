"""Loan amortization — compute monthly payment and total interest."""

from dataclasses import dataclass


@dataclass(frozen=True)
class AmortizationResult:
    monthly_payment: float
    total_interest: float
    total_cost: float


def amortize(
    principal: float,
    annual_rate: float,
    term_years: int,
) -> AmortizationResult:
    """Compute fixed monthly payment using the standard amortization formula."""
    if principal <= 0 or term_years <= 0:
        return AmortizationResult(0.0, 0.0, 0.0)

    if annual_rate <= 0:
        monthly = principal / (term_years * 12)
        return AmortizationResult(monthly, 0.0, principal)

    monthly_rate = annual_rate / 12
    num_payments = term_years * 12
    monthly = principal * (
        monthly_rate * (1 + monthly_rate) ** num_payments
        / ((1 + monthly_rate) ** num_payments - 1)
    )
    total_cost = monthly * num_payments
    total_interest = total_cost - principal

    return AmortizationResult(
        monthly_payment=monthly,
        total_interest=total_interest,
        total_cost=total_cost,
    )

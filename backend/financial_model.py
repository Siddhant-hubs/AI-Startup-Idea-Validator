"""Transparent, assumption-driven startup unit-economics calculator.

This is a scenario model, not a forecast. It intentionally does not invent
market demand, conversion rates, or customer counts.
"""
from math import ceil
from typing import Any


def calculate_scenario(
    *,
    monthly_price: float,
    paying_customers: int,
    new_customers_per_month: int,
    fixed_monthly_cost: float,
    variable_cost_per_customer: float,
    acquisition_cost_per_customer: float,
    cash_available: float,
) -> dict[str, Any]:
    values = {
        "monthly_price": monthly_price,
        "fixed_monthly_cost": fixed_monthly_cost,
        "variable_cost_per_customer": variable_cost_per_customer,
        "acquisition_cost_per_customer": acquisition_cost_per_customer,
        "cash_available": cash_available,
    }
    if any(value < 0 for value in values.values()):
        raise ValueError("Financial assumptions cannot be negative.")
    if paying_customers < 0 or new_customers_per_month < 0:
        raise ValueError("Customer counts cannot be negative.")
    if variable_cost_per_customer > monthly_price:
        raise ValueError("Variable cost per customer cannot exceed monthly price.")
    if monthly_price == 0 and paying_customers:
        raise ValueError("Monthly price must be greater than zero when customers are paying.")

    mrr = monthly_price * paying_customers
    variable_costs = variable_cost_per_customer * paying_customers
    acquisition_spend = acquisition_cost_per_customer * new_customers_per_month
    gross_profit = mrr - variable_costs
    gross_margin = (gross_profit / mrr * 100) if mrr else 0.0
    net_monthly_result = gross_profit - fixed_monthly_cost - acquisition_spend

    contribution_after_acquisition = monthly_price - variable_cost_per_customer
    break_even_customers = (
        ceil((fixed_monthly_cost + acquisition_spend) / contribution_after_acquisition)
        if contribution_after_acquisition > 0
        else None
    )
    runway_months = (
        round(cash_available / abs(net_monthly_result), 1)
        if net_monthly_result < 0 and cash_available > 0
        else None
    )

    return {
        "monthly_recurring_revenue": round(mrr, 2),
        "gross_profit": round(gross_profit, 2),
        "gross_margin_percent": round(gross_margin, 1),
        "monthly_acquisition_spend": round(acquisition_spend, 2),
        "estimated_monthly_net_result": round(net_monthly_result, 2),
        "break_even_paying_customers": break_even_customers,
        "estimated_cash_runway_months": runway_months,
        "status": "operating_surplus" if net_monthly_result >= 0 else "monthly_deficit",
        "assumptions": {
            "monthly_price": monthly_price,
            "paying_customers": paying_customers,
            "new_customers_per_month": new_customers_per_month,
            "fixed_monthly_cost": fixed_monthly_cost,
            "variable_cost_per_customer": variable_cost_per_customer,
            "acquisition_cost_per_customer": acquisition_cost_per_customer,
            "cash_available": cash_available,
        },
        "methodology_note": (
            "Scenario arithmetic based only on the submitted assumptions. "
            "Break-even includes this month's acquisition spend and assumes "
            "the current customer count is the paying base. It excludes taxes, "
            "financing, churn, payment fees, one-time setup costs and working-capital timing."
        ),
    }

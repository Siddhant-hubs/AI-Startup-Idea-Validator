"""Unit tests for the assumption-driven financial scenario calculator."""
import pytest
from financial_model import calculate_scenario


def test_profitable_scenario_calculates_mrr_margin_and_surplus():
    result = calculate_scenario(
        monthly_price=1000, paying_customers=100, new_customers_per_month=10,
        fixed_monthly_cost=30000, variable_cost_per_customer=200,
        acquisition_cost_per_customer=100, cash_available=50000,
    )
    assert result["monthly_recurring_revenue"] == 100000
    assert result["gross_profit"] == 80000
    assert result["gross_margin_percent"] == 80.0
    assert result["monthly_acquisition_spend"] == 1000
    assert result["estimated_monthly_net_result"] == 49000
    assert result["break_even_paying_customers"] == 39
    assert result["status"] == "operating_surplus"


def test_deficit_scenario_reports_cash_runway():
    result = calculate_scenario(
        monthly_price=100, paying_customers=10, new_customers_per_month=0,
        fixed_monthly_cost=5000, variable_cost_per_customer=20,
        acquisition_cost_per_customer=0, cash_available=9960,
    )
    assert result["estimated_monthly_net_result"] == -4200
    assert result["estimated_cash_runway_months"] == 2.4
    assert result["status"] == "monthly_deficit"


@pytest.mark.parametrize("overrides", [
    {"monthly_price": -1},
    {"fixed_monthly_cost": -1},
    {"variable_cost_per_customer": 101},
    {"paying_customers": -1},
    {"new_customers_per_month": -1},
])
def test_invalid_financial_assumptions_are_rejected(overrides):
    values = dict(
        monthly_price=100, paying_customers=10, new_customers_per_month=2,
        fixed_monthly_cost=500, variable_cost_per_customer=20,
        acquisition_cost_per_customer=5, cash_available=1000,
    )
    values.update(overrides)
    with pytest.raises(ValueError):
        calculate_scenario(**values)

from myproject.model import amortize


def test_standard_loan():
    result = amortize(principal=200_000, annual_rate=0.06, term_years=30)
    assert 1199 < result.monthly_payment < 1200
    assert result.total_interest > 0


def test_zero_rate_loan():
    result = amortize(principal=120_000, annual_rate=0.0, term_years=10)
    assert result.monthly_payment == 1000.0
    assert result.total_interest == 0.0

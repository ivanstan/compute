"""Entry point — wires hook I/O to the loan amortization model."""

from myproject.airelabs import (
    number_result,
    read_hook_input,
    require_number,
    write_hook_output,
)
from myproject.model import amortize


def main() -> None:
    hook_input = read_hook_input()

    principal = float(require_number(hook_input, "principal", unit="USD"))
    annual_rate = float(require_number(hook_input, "annual_rate", unit=""))
    term_years = float(require_number(hook_input, "term_years", unit="years"))

    result = amortize(
        principal=principal,
        annual_rate=annual_rate,
        term_years=int(term_years),
    )

    write_hook_output([
        number_result("monthly_payment", result.monthly_payment, "USD"),
        number_result("total_interest", result.total_interest, "USD"),
        number_result("total_cost", result.total_cost, "USD"),
    ])


if __name__ == "__main__":
    main()

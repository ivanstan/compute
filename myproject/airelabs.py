"""Aire Labs hook protocol helpers."""

import json
import os
from decimal import Decimal

_TWO_PLACES = Decimal("0.01")


class HookInput:
    """Parsed HookInput — provides lookup by parameter name."""

    def __init__(self, raw: dict) -> None:
        self._params = {
            p["name"]: p for p in raw.get("parametersV1", [])
        }

    def require(self, name: str) -> dict:
        param = self._params.get(name)
        if param is None:
            raise KeyError(f"missing required parameter: {name!r}")
        return param


def read_hook_input() -> HookInput:
    """Read and parse HookInput from AIRELABS_HOOK_INPUT_PATH."""
    path = os.environ["AIRELABS_HOOK_INPUT_PATH"]
    with open(path) as f:
        return HookInput(json.load(f))


def require_number(hook_input: HookInput, name: str, *, unit: str) -> Decimal:
    """Extract a numeric parameter as an exact Decimal."""
    param = hook_input.require(name)
    number = param.get("number")
    if number is None:
        raise TypeError(f"parameter {name!r}: expected 'number' field")
    if number.get("unit", "") != unit:
        raise ValueError(
            f"parameter {name!r}: expected unit {unit!r}, "
            f"got {number.get('unit', '')!r}"
        )
    return Decimal(number["value"])


def number_result(name: str, value: float | Decimal, unit: str) -> dict:
    """Build a HookResult entry with a number value."""
    d = Decimal(str(value)).quantize(_TWO_PLACES)
    return {"name": name, "number": {"value": str(d), "unit": unit}}


def write_hook_output(results: list[dict]) -> None:
    """Write HookOutput to AIRELABS_HOOK_OUTPUT_PATH."""
    path = os.environ["AIRELABS_HOOK_OUTPUT_PATH"]
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        json.dump({"results": results}, f, indent=2)

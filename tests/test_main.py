import json

from myproject.__main__ import main


def test_end_to_end(tmp_path, monkeypatch):
    input_path = tmp_path / "hook-input.json"
    input_path.write_text(json.dumps({
        "parametersV1": [
            {"name": "principal", "number": {"value": "200000", "unit": "USD"}},
            {"name": "annual_rate", "number": {"value": "0.06"}},
            {"name": "term_years", "number": {"value": "30", "unit": "years"}},
        ]
    }))
    output_path = tmp_path / "hook-output.json"

    monkeypatch.setenv("AIRELABS_HOOK_INPUT_PATH", str(input_path))
    monkeypatch.setenv("AIRELABS_HOOK_OUTPUT_PATH", str(output_path))

    main()

    data = json.loads(output_path.read_text())
    results = {r["name"]: r for r in data["results"]}
    assert float(results["monthly_payment"]["number"]["value"]) > 0
    assert float(results["total_interest"]["number"]["value"]) > 0
    assert float(results["total_cost"]["number"]["value"]) > 0

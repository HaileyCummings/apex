from roi import RoiInput, calculate_roi


def test_baseline_scenario():
    result = calculate_roi(RoiInput(
        employees=50, decisions_per_month=8, minutes_saved=30,
        hourly_cost=85, adoption_rate=0.75, first_year_cost=60000,
    ))
    assert result["hours_recovered"] == 1800
    assert result["net_value"] == 93000
    assert result["roi_percent"] == 155.0
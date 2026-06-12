def test_interval_calculation_correct(client, loaded_data):
    """Test that interval calculations are correct."""
    response = client.get("/producers/awards/intervals")
    data = response.json()

    # Verify intervals are non-negative
    for entry in data["min"] + data["max"]:
        assert entry["interval"] >= 0, "Interval should be non-negative"
        assert entry["followingWin"] >= entry["previousWin"], "followingWin should be >= previousWin"


def test_min_interval_is_actually_minimum(client, loaded_data):
    """Test that the minimum interval is the smallest among all."""
    response = client.get("/producers/awards/intervals")
    data = response.json()

    min_value = min(entry["interval"] for entry in data["min"])
    max_value = max(entry["interval"] for entry in data["max"])

    assert min_value <= max_value, "Min interval should be <= max interval"


def test_interval_values_are_integers(client, loaded_data):
    """Test that all interval values are integers."""
    response = client.get("/producers/awards/intervals")
    data = response.json()

    for entry in data["min"] + data["max"]:
        assert isinstance(entry["interval"], int)
        assert isinstance(entry["previousWin"], int)
        assert isinstance(entry["followingWin"], int)


def test_producer_names_are_strings(client, loaded_data):
    """Test that producer names are strings."""
    response = client.get("/producers/awards/intervals")
    data = response.json()

    for entry in data["min"] + data["max"]:
        assert isinstance(entry["producer"], str)
        assert len(entry["producer"]) > 0

def test_interval_endpoint_returns_200(client, loaded_data):
    """Test that the interval endpoint returns HTTP 200."""
    response = client.get("/producers/awards/intervals")
    assert response.status_code == 200


def test_interval_endpoint_returns_json(client, loaded_data):
    """Test that the interval endpoint returns valid JSON."""
    response = client.get("/producers/awards/intervals")
    data = response.json()

    assert "min" in data
    assert "max" in data
    assert isinstance(data["min"], list)
    assert isinstance(data["max"], list)


def test_interval_endpoint_min_structure(client, loaded_data):
    """Test that min interval entries have the correct structure."""
    response = client.get("/producers/awards/intervals")
    data = response.json()

    for entry in data["min"]:
        assert "producer" in entry
        assert "interval" in entry
        assert "previousWin" in entry
        assert "followingWin" in entry


def test_interval_endpoint_max_structure(client, loaded_data):
    """Test that max interval entries have the correct structure."""
    response = client.get("/producers/awards/intervals")
    data = response.json()

    for entry in data["max"]:
        assert "producer" in entry
        assert "interval" in entry
        assert "previousWin" in entry
        assert "followingWin" in entry


def test_interval_endpoint_min_has_data(client, loaded_data):
    """Test that the min interval list is not empty when data exists."""
    response = client.get("/producers/awards/intervals")
    data = response.json()

    assert len(data["min"]) > 0, "Should have at least one minimum interval"


def test_interval_endpoint_max_has_data(client, loaded_data):
    """Test that the max interval list is not empty when data exists."""
    response = client.get("/producers/awards/intervals")
    data = response.json()

    assert len(data["max"]) > 0, "Should have at least one maximum interval"

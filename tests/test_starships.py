
import requests
from unittest.mock import patch

from src import starships


class FakeResponse:
    """Simulates an API response."""

    def __init__(self, data):
        self.data = data

    def raise_for_status(self):
        pass

    def json(self):
        return self.data


def test_fetch_starships_multiple_pages():
    """Verify that pagination retrieves all starships."""

    first_ship = {"name": "Millennium Falcon"}
    second_ship = {"name": "X-wing"}

    responses = [
        FakeResponse({
            "results": [first_ship],
            "next": "https://swapi.dev/api/starships/?page=2"
        }),
        FakeResponse({
            "results": [second_ship],
            "next": None
        })
    ]

    with patch("src.starships.requests.get",
               side_effect=responses) as mock_get:

        result = starships.fetch_starships()

    assert len(result) == 2
    assert result[0]["name"] == "Millennium Falcon"
    assert result[1]["name"] == "X-wing"
    assert mock_get.call_count == 2


def test_fetch_starships_connection_error():
    """Verify that connection errors are handled."""

    with patch(
        "src.starships.requests.get",
        side_effect=requests.exceptions.ConnectionError("API unavailable")
    ):
        result = starships.fetch_starships()

    assert result is None


def test_fetch_starships_invalid_response():
    """Verify that unexpected API responses are handled."""

    response = FakeResponse({"unexpected": "data"})

    with patch("src.starships.requests.get", return_value=response):
        result = starships.fetch_starships()

    assert result is None


def test_display_starships(capsys):
    """Verify that starship information displays correctly."""

    ships = [
        {
            "name": "Millennium Falcon",
            "model": "YT-1300 light freighter",
            "manufacturer": "Corellian Engineering Corporation",
            "starship_class": "Light freighter"
        }
    ]

    starships.display_starships(ships)

    output = capsys.readouterr().out

    assert "Millennium Falcon" in output
    assert "YT-1300 light freighter" in output
    assert "Corellian Engineering Corporation" in output
    assert "Light freighter" in output
    assert "Total starships retrieved: 1" in output

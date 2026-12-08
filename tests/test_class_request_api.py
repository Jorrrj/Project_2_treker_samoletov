from unittest.mock import MagicMock, patch

from src.class_request_api import APIAdapter


@patch("requests.get")
def test_api_class(mock_get, aer_list_api_1, aer_list_api_2):
    mock_request_1 = MagicMock()
    mock_request_1.json.return_value = aer_list_api_1
    mock_request_2 = MagicMock()
    mock_request_2.json.return_value = aer_list_api_2

    def side_effect(url, *args, **kwargs):
        if url == "https://nominatim.openstreetmap.org/search":
            return mock_request_1
        elif url == "https://opensky-network.org/api/states/all?":
            return mock_request_2

    mock_get.side_effect = side_effect
    aer = APIAdapter()
    aer.get_aeroplanes("Canada")
    assert aer.aeroplanes[0] == [
        "a5822b",
        "N454NG  ",
        "United States",
        1796752478,
        1796752478,
        -73.7684,
        42.9866,
        708.66,
        False,
        109.51,
        333.19,
        -0.33,
        None,
        701.04,
        "0325",
        False,
        0,
    ]

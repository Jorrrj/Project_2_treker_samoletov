import pytest

from src.info_aeroplanes import InfoAeroplanes


@pytest.fixture
def aer_list_api_1():
    return [
        {
            "place_id": 374796551,
            "licence": "Data © OpenStreetMap contributors, ODbL 1.0. http://osm.org/copyright",
            "osm_type": "relation",
            "osm_id": 1428125,
            "lat": "61.0666922",
            "lon": "-107.9917070",
            "class": "boundary",
            "type": "administrative",
            "place_rank": 4,
            "importance": 0.9082390417046676,
            "addresstype": "country",
            "name": "Canada",
            "display_name": "Canada",
            "boundingbox": ["41.6765597", "83.3362128", "-141.0027500", "-52.3237664"],
        }
    ]


@pytest.fixture
def aer_list_api_2():
    return {
        "time": 1796752479,
        "states": [
            [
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
            ],
            [
                "a5d203",
                "N474X   ",
                "United States",
                1796752478,
                1796752478,
                -84.8968,
                42.5657,
                5989.32,
                False,
                230.31,
                117.25,
                12.68,
                None,
                5905.5,
                "4141",
                False,
                0,
            ],
        ],
    }


@pytest.fixture
def test_air_list():
    aer1 = InfoAeroplanes("Canada", "FGDJ", 5210.3, 8120.2)
    aer2 = InfoAeroplanes("USA", "FGDJ", 4210.2, 9120.1)
    aer3 = InfoAeroplanes("united states", "FGDJ", 2514.1, 4528.1)
    return [aer1, aer2, aer3]

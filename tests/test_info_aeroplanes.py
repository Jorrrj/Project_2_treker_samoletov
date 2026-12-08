import pytest

from src.info_aeroplanes import InfoAeroplanes


def test_info_aeroplanes():
    aer1 = InfoAeroplanes("Canada", "FGDJ", 5210, 8120)
    aer2 = InfoAeroplanes("Canada", "FGDJ", 4210, 9120)
    assert aer1.country == "canada"
    assert aer1 >= aer2
    assert aer1 <= aer2

    with pytest.raises(ValueError):
        assert InfoAeroplanes(2, "FGDJ", 5210, 8120)

    aer3 = InfoAeroplanes("Canada", "FGDJ", "", 8120)
    assert aer3.velocity == 0

    aer_list = InfoAeroplanes.list_air(
        [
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
        ]
    )
    assert aer_list[0].country == "united states"

from src.utils import filter_aeroplanes, get_aeroplanes_by_altitude, get_top_aeroplanes


def test_utils(test_air_list):
    assert filter_aeroplanes(test_air_list, ["canada"])[0].country == "canada"
    assert get_aeroplanes_by_altitude(test_air_list, "4000 - 5000")[0].country == "united states"
    assert get_top_aeroplanes(test_air_list, 1)[0].country == "canada"

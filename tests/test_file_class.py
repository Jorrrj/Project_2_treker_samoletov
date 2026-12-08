import os

from src.file_class import FileAir
from src.info_aeroplanes import InfoAeroplanes


def test_file_class():
    file_path = FileAir(os.path.join(os.path.dirname(__file__), "..", "data", "test_file.json"))
    air = InfoAeroplanes("Canada", "FGDJ", 5210, 8120)
    file_path.add_info(air)
    assert file_path.read_info() == [{"callsign": "fgdj", "country": "canada", "geo_altitude": 0, "velocity": 0}]

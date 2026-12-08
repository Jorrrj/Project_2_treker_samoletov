import json
from abc import ABC, abstractmethod
from json import JSONDecodeError

from src.info_aeroplanes import InfoAeroplanes


class FileWork(ABC):
    """Абстрактный класс определяющий общие методы работы с файлом по самолетам"""

    @abstractmethod
    def add_info(self, info_aeroplanes: InfoAeroplanes) -> None:
        pass

    @abstractmethod
    def read_info(self) -> None:
        pass

    @abstractmethod
    def del_info(self, info_aeroplanes: InfoAeroplanes) -> None:
        pass


class FileAir(FileWork):
    """Класс для работы с файлом по самолетам"""

    def __init__(self, file):
        self.file = file

    def add_info(self, info_aeroplanes: InfoAeroplanes) -> None:
        with open(self.file, "a+", encoding="UTF-8") as f:
            f.seek(0)
            try:
                data = json.load(f)
            except JSONDecodeError:
                data = []

            aeroplanes = {
                "country": info_aeroplanes.country,
                "callsign": info_aeroplanes.callsign,
                "velocity": info_aeroplanes.velocity,
                "geo_altitude": info_aeroplanes.geo_altitude,
            }
            data.append(aeroplanes)
            f.seek(0)
            f.truncate()
            json.dump(data, f, ensure_ascii=False, indent=4)

    def read_info(self) -> None:
        with open(self.file, "r", encoding="UTF-8") as f:
            data = json.load(f)
            return data

    def del_info(self, info_aeroplanes: InfoAeroplanes) -> None:
        pass

class InfoAeroplanes:
    """Класс работы с информацией по самолетам"""

    def __init__(self, country, callsign, velocity, geo_altitude):
        self.country = self.valid_str(country)
        self.callsign = self.valid_str(callsign)
        self.velocity = self.valid_float(velocity)
        self.geo_altitude = self.valid_float(geo_altitude)

    def __ge__(self, other):
        """Метод сравнения скоростей самолетов"""
        return self.velocity >= other.velocity

    def __le__(self, other):
        """Метод сравнения высот самолетов"""
        return self.geo_altitude <= other.geo_altitude

    @staticmethod
    def valid_str(string):
        if not isinstance(string, str):
            raise ValueError("Неверный тип данных")

        else:
            string = string.lower()
        return string

    @staticmethod
    def valid_float(number):
        if not isinstance(number, float):
            number = 0
        return number

    @staticmethod
    def list_air(aeroplanes):
        """Получение списка информации по самолетам полученных из API"""
        air_list = []
        for air in aeroplanes:
            air = InfoAeroplanes(air[2], air[1], air[9], air[13])
            air_list.append(air)
        return air_list

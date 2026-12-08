


def filter_aeroplanes(aeroplanes, filter_words):
    """Фильтрация самолетов по списку стран"""
    aeroplanes_list = []
    for word in filter_words:
        for aers in aeroplanes:
            if aers.country == word.lower():
                aeroplanes_list.append(aers)
    return aeroplanes_list


def get_aeroplanes_by_altitude(aeroplanes, altitude_range):
    """Функция фильтрации самолетов по высоте"""
    altitude_range = altitude_range.split(" - ")
    aeroplanes_list = []
    for aers in aeroplanes:
        if int(altitude_range[0]) < aers.geo_altitude < int(altitude_range[1]):
            aeroplanes_list.append(aers)
    return aeroplanes_list


def get_top_aeroplanes(aeroplanes, top_n):
    """Вывод топ n самолетов по скорости"""
    sorted_list = sorted(aeroplanes, key=lambda x: x.velocity, reverse=True)
    return sorted_list[0:top_n]

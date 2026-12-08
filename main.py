from src.class_request_api import APIAdapter
from src.info_aeroplanes import InfoAeroplanes
from src.utils import filter_aeroplanes, get_aeroplanes_by_altitude, get_top_aeroplanes


def main():
    country = input("Введите название страны: \n")
    top_n = int(input("Введите количество самолетов для вывода в топ N: \n"))
    filter_words = input("Введите названия стран для фильтрации по стране регистрации(через запятую): \n").split(", ")
    altitude_range = input("Введите диапазон высот полета(Например 10000 - 15000): \n")
    api = APIAdapter()
    api.get_aeroplanes(country)
    aeroplanes = InfoAeroplanes.list_air(api.aeroplanes)
    filtered_aeroplanes = filter_aeroplanes(aeroplanes, filter_words)
    ranged_aeroplanes = get_aeroplanes_by_altitude(filtered_aeroplanes, altitude_range)
    top_aeroplanes = get_top_aeroplanes(ranged_aeroplanes, top_n)
    print(f"Топ - {top_n} самолетов по скорости: ")
    count = 1
    for i in top_aeroplanes:
        print(f"{count}. борт: {i.callsign} скорость - {i.velocity}")
        count += 1


if __name__ == "__main__":
    main()

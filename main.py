from utils.statistics import calculate_average, find_min, find_max
from utils.reader import read_numbers


def main():
    numbers = read_numbers("data/measurements.txt")

    print("Прочитано значений:", len(numbers))
    print("Данные:", numbers)
    print("Среднее арифметическое:", calculate_average(numbers))
    print("Минимум:", find_min(numbers))
    print("Максимум:", find_max(numbers))


if __name__ == "__main__":
    main()

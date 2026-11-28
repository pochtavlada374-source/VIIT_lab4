from pathlib import Path
from utils.reader import read_numbers
from utils.statistics import calculate_average, find_min, find_max


def main():
    logs_dir = Path("logs")
    logs_dir.mkdir(exist_ok=True)
    data_file = Path("data") / "measurements.txt"

    try:
        numbers = read_numbers(data_file)
    except FileNotFoundError:
        print(f"Ошибка: файл {data_file} не найден")
        return
    except ValueError:
        print("Ошибка: файл содержит некорректные данные")
        return

    print("Количество значений:", len(numbers))
    print("Среднее:", calculate_average(numbers))
    print("Минимум:", find_min(numbers))
    print("Максимум:", find_max(numbers))


if __name__ == "__main__":
    main()

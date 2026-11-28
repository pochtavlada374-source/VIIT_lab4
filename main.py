from pathlib import Path
from utils.reader import read_numbers
from utils.statistics import calculate_average, find_min, find_max


def main():
    print(Path.cwd())
    file_path = Path("data") / "measurements.txt"
    print(file_path)
    print(file_path.exists())
    logs_dir = Path("logs")
    logs_dir.mkdir(exist_ok=True)
    numbers = read_numbers("data/measurements.txt")
    print("Количество значений:", len(numbers))
    print("Среднее:", calculate_average(numbers))
    print("Минимум:", find_min(numbers))
    print("Максимум:", find_max(numbers))


if __name__ == "__main__":
    main()

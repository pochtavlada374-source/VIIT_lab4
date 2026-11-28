import json
import logging
from pathlib import Path
from utils.reader import read_numbers
from utils.statistics import calculate_average, find_min, find_max, validate_numbers


def main():
    with open("config.json", "r", encoding="utf-8") as f:
        config = json.load(f)

    input_file = config["input_file"]
    log_file = config["log_file"]

    logs_dir = Path(log_file).parent
    logs_dir.mkdir(exist_ok=True)

    logging.basicConfig(
        filename=log_file,
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"
    )
    logger = logging.getLogger(__name__)
    logger.info("Программа запущена")

    try:
        numbers = read_numbers(input_file)
        logger.info(f"Файл {input_file} успешно прочитан")
        logger.info(f"Количество прочитанных значений: {len(numbers)}")
        validate_numbers(numbers)
    except FileNotFoundError:
        msg = f"Ошибка: файл {input_file} не найден"
        print(msg)
        logger.error(msg)
        return
    except ValueError as e:
        msg = f"Ошибка: {e}"
        print(msg)
        logger.error(msg)
        return

    print("Количество значений:", len(numbers))
    print("Среднее:", calculate_average(numbers))
    print("Минимум:", find_min(numbers))
    print("Максимум:", find_max(numbers))

    logger.info("Программа завершила работу успешно")


if __name__ == "__main__":
    main()

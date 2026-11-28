from utils.statistics import calculate_average, find_min, find_max


def main():

    numbers = [10, 20, 40, 100]

    print(f"Список чисел: {numbers}")
    print(f"Среднее арифметическое: {calculate_average(numbers):.2f}")
    print(f"Минимум: {find_min(numbers)}")
    print(f"Максимум: {find_max(numbers)}")


if __name__ == "__main__":
    main()

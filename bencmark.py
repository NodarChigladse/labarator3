import csv
import re
import subprocess
import time


sizes = [
    10, 15, 20, 30, 40, 50, 70, 100,
    150, 200, 500, 1000, 2000, 3000, 4000, 5000
]

crossing_sizes = list(range(2, 121, 2))
large_sizes = [100, 500, 1000]

all_sizes = sorted(set(sizes + crossing_sizes + large_sizes))

cases = 5


def get_repeats(size):
    if size <= 200:
        return 20

    return 6


def read_numbers(filename):
    with open(filename, "r", encoding="utf-8") as file:
        return file.read().strip()


def measure_case(size, case):
    filename = f"data_{size}_{case}.txt"
    numbers = read_numbers(filename)

    repeats = get_repeats(size)

    case_results = []

    for repeat in range(repeats):
        if repeat % 2 == 0:
            order = [1, 2]
        else:
            order = [2, 1]

        insertion_time = 0
        merge_time = 0

        for choice in order:
            process = subprocess.run(
                ["lab3.exe"],
                input=f"{choice}\n{numbers}\n0\n",
                text=True,
                encoding="cp1251",
                errors="replace",
                capture_output=True
            )

            output = process.stdout + process.stderr

            if process.returncode != 0:
                print(output)
                raise RuntimeError("Ошибка выполнения lab3.exe")

            match = re.search(
                r"Время сортировки:\s*([0-9]+(?:[.,][0-9]+)?)\s*мкс",
                output
            )

            if match is None:
                print(output)
                raise ValueError("Не удалось получить время сортировки.")

            elapsed = float(match.group(1).replace(",", ".")) / 1000

            if choice == 1:
                insertion_time = elapsed
            else:
                merge_time = elapsed

        case_results.append({
            "n": size,
            "case": case,
            "repeat": repeat + 1,
            "insertion_ms": insertion_time,
            "merge_ms": merge_time,
            "first_algorithm": order[0]
        })

    return case_results


def run_benchmark():
    results = []

    start_time = time.time()

    for size in all_sizes:
        repeats = get_repeats(size)

        print(
            f"\nТестирование {size} элементов: "
            f"{cases} наборов, {repeats} повторов"
        )

        for case in range(cases):
            case_results = measure_case(size, case)
            results.extend(case_results)

            print(
                f"Набор {case + 1}/{cases} завершён",
                end="\r"
            )

        print(f"Тестирование {size} элементов завершено.")

    with open(
        "benchmark_results.csv",
        "w",
        newline="",
        encoding="utf-8"
    ) as file:
        fieldnames = [
            "n",
            "case",
            "repeat",
            "insertion_ms",
            "merge_ms",
            "first_algorithm"
        ]

        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()
        writer.writerows(results)

    elapsed = time.time() - start_time

    print("\nБенчмарк завершён.")
    print(f"Всего измерений: {len(results)}")
    print(f"Общее время: {elapsed:.2f} секунд")
    print("Результаты сохранены в benchmark_results.csv")


run_benchmark()
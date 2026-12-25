
import subprocess
import statistics
import re
from pathlib import Path
import matplotlib.pyplot as plt


folder = Path(__file__).resolve().parent
program = folder / "lab3.exe"

small_sizes = [5, 10, 15, 20, 30, 40, 50, 70, 100, 150, 200]
large_sizes = [500, 1000, 2000, 3000, 4000, 5000]

repeats = 20

results = {
    "insertion": {},
    "merge": {}
}


def read_numbers(size):
    filename = folder / f"data_{size}.txt"

    if not filename.exists():
        raise FileNotFoundError(f"Не найден {filename.name}")

    with open(filename, "r", encoding="utf-8") as file:
        return file.read().strip()


def measure_sort(choice, numbers):
    input_data = f"{choice}\n{numbers}\n0\n"

    process = subprocess.run(
        [str(program)],
        input=input_data,
        text=True,
        capture_output=True,
        encoding="utf-8",
        errors="replace",
        cwd=folder
    )

    if process.returncode != 0:
        raise RuntimeError("Ошибка выполнения lab3.exe")

    match = re.search(
        r"Time:\s*([0-9.,]+)",
        process.stdout
    )

    if match is None:
        raise RuntimeError(
            "Не найдено время сортировки в выводе программы:\n"
            + process.stdout
        )

    return float(match.group(1).replace(",", "."))


def run_benchmark():
    if not program.exists():
        raise FileNotFoundError("Сначала собери lab3.exe")

    all_sizes = sorted(set(small_sizes + large_sizes))

    for size in all_sizes:
        numbers = read_numbers(size)

        insertion_results = []
        merge_results = []

        print(f"Тестирование {size} элементов...")

        for i in range(repeats):
            if i % 2 == 0:
                insertion_results.append(measure_sort(1, numbers))
                merge_results.append(measure_sort(2, numbers))
            else:
                merge_results.append(measure_sort(2, numbers))
                insertion_results.append(measure_sort(1, numbers))

        results["insertion"][size] = statistics.median(insertion_results)
        results["merge"][size] = statistics.median(merge_results)

        print(
            f"Вставками: {results['insertion'][size]:.4f} мкс"
        )
        print(
            f"Слиянием: {results['merge'][size]:.4f} мкс\n"
        )


def save_results():
    filename = folder / "benchmark_results.txt"

    with open(filename, "w", encoding="utf-8") as file:
        file.write("Сравнение алгоритмов сортировки\n")
        file.write("Размер;Вставками (мкс);Слиянием (мкс)\n")

        for size in sorted(results["insertion"]):
            file.write(
                f"{size};"
                f"{results['insertion'][size]:.6f};"
                f"{results['merge'][size]:.6f}\n"
            )

    print("Результаты сохранены в benchmark_results.txt")


def draw_graph():
    fig, axes = plt.subplots(1, 2, figsize=(13, 5))

    for ax, sizes, title in [
        (axes[0], large_sizes, "Большие последовательности"),
        (axes[1], small_sizes, "Маленькие последовательности")
    ]:
        insertion = [results["insertion"][n] for n in sizes]
        merge = [results["merge"][n] for n in sizes]

        ax.plot(
            sizes,
            insertion,
            marker="o",
            label="Сортировка вставками"
        )

        ax.plot(
            sizes,
            merge,
            marker="o",
            label="Сортировка слиянием"
        )

        ax.set_title(title)
        ax.set_xlabel("Количество элементов")
        ax.set_ylabel("Время (мкс)")
        ax.grid(True)
        ax.legend()

    fig.suptitle("Сравнение алгоритмов сортировки")
    fig.tight_layout()

    filename = folder / "benchmark.png"
    plt.savefig(filename, dpi=300)
    plt.show()

    print("График сохранён в benchmark.png")


run_benchmark()
save_results()
draw_graph()
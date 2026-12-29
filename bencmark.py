import subprocess
import re
import statistics
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.lines import Line2D


sizes = [
    10, 15, 20, 30, 40, 50, 70, 100,
    150, 200, 500, 1000, 2000, 3000, 4000, 5000
]

crossing_sizes = list(range(20, 121, 4))
large_sizes = [100, 500, 1000]

all_sizes = sorted(set(sizes + crossing_sizes + large_sizes))

cases = 5
repeats = 30

results = {}


def read_numbers(filename):
    with open(filename, "r") as file:
        return file.read().strip()


def measure_sort(choice, numbers):
    process = subprocess.run(
        ["lab3.exe"],
        input=f"{choice}\n{numbers}\n0\n",
        text=True,
        capture_output=True
    )

    output = process.stdout + process.stderr

    match = re.search(
        r"Время сортировки:\s*([0-9]+(?:[.,][0-9]+)?)\s*мкс",
        output
    )

    if match is None:
        print("Ошибка измерения:")
        print(output)
        raise ValueError("Не удалось получить время сортировки")

    return float(match.group(1).replace(",", ".")) / 1000


def run_benchmark():
    for size in all_sizes:
        insertion_cases = []
        merge_cases = []

        print(f"\nТестирование {size} элементов...")

        for case in range(cases):
            filename = f"data_{size}_{case}.txt"
            numbers = read_numbers(filename)

            insertion_times = []
            merge_times = []

            for repeat in range(repeats):
                if repeat % 2 == 0:
                    insertion_times.append(measure_sort(1, numbers))
                    merge_times.append(measure_sort(2, numbers))
                else:
                    merge_times.append(measure_sort(2, numbers))
                    insertion_times.append(measure_sort(1, numbers))

            insertion_cases.append(statistics.median(insertion_times))
            merge_cases.append(statistics.median(merge_times))

        insertion_average = statistics.mean(insertion_cases)
        merge_average = statistics.mean(merge_cases)

        results[size] = {
            "insertion": insertion_average,
            "merge": merge_average
        }

        print(f"Вставками: {insertion_average:.6f} мс")
        print(f"Слиянием: {merge_average:.6f} мс")


def save_results():
    with open("benchmark_results.txt", "w", encoding="utf-8") as file:
        file.write("Количество элементов;Вставками (мс);Слиянием (мс)\n")

        for size in all_sizes:
            insertion = results[size]["insertion"]
            merge = results[size]["merge"]

            file.write(
                f"{size};{insertion:.6f};{merge:.6f}\n"
            )


def fit_insertion(x, y):
    x = np.array(x, dtype=float) / 1000
    y = np.array(y, dtype=float)

    matrix = np.column_stack((
        x ** 2,
        x,
        np.ones(len(x))
    ))

    return np.linalg.lstsq(matrix, y, rcond=None)[0]


def fit_merge(x, y):
    x = np.array(x, dtype=float)
    y = np.array(y, dtype=float)

    matrix = np.column_stack((
        x * np.log2(x),
        x,
        np.ones(len(x))
    ))

    return np.linalg.lstsq(matrix, y, rcond=None)[0]


def insertion_model(x, coefficients):
    x = np.array(x, dtype=float) / 1000

    a, b, c = coefficients

    return a * x ** 2 + b * x + c


def merge_model(x, coefficients):
    x = np.array(x, dtype=float)

    a, b, c = coefficients

    return a * x * np.log2(x) + b * x + c


def setup_graph(title):
    fig, ax = plt.subplots(figsize=(16, 9))

    ax.set_title(title, fontsize=16)
    ax.set_xlabel("Количество элементов", fontsize=12)
    ax.set_ylabel("Среднее время выполнения, мс", fontsize=12)

    ax.grid(
        True,
        linestyle="--",
        linewidth=0.7,
        color="lightgray"
    )

    for spine in ax.spines.values():
        spine.set_color("black")
        spine.set_linewidth(1.2)

    return fig, ax


def draw_insertion(x, insertion):
    coefficients = fit_insertion(x, insertion)

    line_x = np.linspace(min(x), max(x), 500)
    line_y = insertion_model(line_x, coefficients)

    fig, ax = setup_graph(
        "Сортировка вставками"
    )

    ax.scatter(
        x,
        insertion,
        color="royalblue",
        marker="o",
        s=42,
        alpha=0.6
    )

    ax.plot(
        line_x,
        line_y,
        color="royalblue",
        linewidth=2.5
    )

    legend = [
        Line2D(
            [0], [0],
            marker="o",
            color="none",
            markerfacecolor="royalblue",
            markersize=7,
            alpha=0.6,
            label="Экспериментальные значения"
        ),
        Line2D(
            [0], [0],
            color="royalblue",
            linewidth=2.5,
            label="Аппроксимация МНК"
        )
    ]

    ax.legend(handles=legend)

    fig.savefig("insertion.png", dpi=300, bbox_inches="tight")
    plt.close(fig)


def draw_merge(x, merge):
    coefficients = fit_merge(x, merge)

    line_x = np.linspace(min(x), max(x), 500)
    line_y = merge_model(line_x, coefficients)

    fig, ax = setup_graph(
        "Сортировка слиянием"
    )

    ax.scatter(
        x,
        merge,
        color="crimson",
        marker="s",
        s=42,
        alpha=0.6
    )

    ax.plot(
        line_x,
        line_y,
        color="crimson",
        linewidth=2.5
    )

    legend = [
        Line2D(
            [0], [0],
            marker="s",
            color="none",
            markerfacecolor="crimson",
            markersize=7,
            alpha=0.6,
            label="Экспериментальные значения"
        ),
        Line2D(
            [0], [0],
            color="crimson",
            linewidth=2.5,
            label="Аппроксимация МНК"
        )
    ]

    ax.legend(handles=legend)

    fig.savefig("merge.png", dpi=300, bbox_inches="tight")
    plt.close(fig)


def draw_comparison(x, insertion, merge, title, filename):
    insertion_coefficients = fit_insertion(x, insertion)
    merge_coefficients = fit_merge(x, merge)

    line_x = np.linspace(min(x), max(x), 500)

    insertion_line = insertion_model(
        line_x,
        insertion_coefficients
    )

    merge_line = merge_model(
        line_x,
        merge_coefficients
    )

    fig, ax = setup_graph(title)

    ax.scatter(
        x,
        insertion,
        color="royalblue",
        marker="o",
        s=42,
        alpha=0.6
    )

    ax.scatter(
        x,
        merge,
        color="crimson",
        marker="s",
        s=42,
        alpha=0.6
    )

    ax.plot(
        line_x,
        insertion_line,
        color="royalblue",
        linewidth=2.5
    )

    ax.plot(
        line_x,
        merge_line,
        color="crimson",
        linewidth=2.5
    )

    legend = [
        Line2D(
            [0], [0],
            marker="o",
            color="none",
            markerfacecolor="royalblue",
            markersize=7,
            alpha=0.6,
            label="Вставками: эксперимент"
        ),
        Line2D(
            [0], [0],
            color="royalblue",
            linewidth=2.5,
            label="Вставками: МНК"
        ),
        Line2D(
            [0], [0],
            marker="s",
            color="none",
            markerfacecolor="crimson",
            markersize=7,
            alpha=0.6,
            label="Слиянием: эксперимент"
        ),
        Line2D(
            [0], [0],
            color="crimson",
            linewidth=2.5,
            label="Слиянием: МНК"
        )
    ]

    ax.legend(handles=legend)

    fig.savefig(filename, dpi=300, bbox_inches="tight")
    plt.close(fig)


def draw_crossing(x, insertion, merge):
    insertion_coefficients = fit_insertion(x, insertion)
    merge_coefficients = fit_merge(x, merge)

    line_x = np.linspace(20, 120, 2000)

    insertion_line = insertion_model(
        line_x,
        insertion_coefficients
    )

    merge_line = merge_model(
        line_x,
        merge_coefficients
    )

    difference = insertion_line - merge_line

    crossings = np.where(
        difference[:-1] * difference[1:] <= 0
    )[0]

    fig, ax = setup_graph(
        "Пересечение графиков сортировок"
    )

    ax.scatter(
        x,
        insertion,
        color="royalblue",
        marker="o",
        s=42,
        alpha=0.6
    )

    ax.scatter(
        x,
        merge,
        color="crimson",
        marker="s",
        s=42,
        alpha=0.6
    )

    ax.plot(
        line_x,
        insertion_line,
        color="royalblue",
        linewidth=2.5
    )

    ax.plot(
        line_x,
        merge_line,
        color="crimson",
        linewidth=2.5
    )

    if len(crossings) > 0:
        i = crossings[0]

        x1 = line_x[i]
        x2 = line_x[i + 1]

        y1 = difference[i]
        y2 = difference[i + 1]

        crossing_x = x1 - y1 * (x2 - x1) / (y2 - y1)

        crossing_y = insertion_model(
            crossing_x,
            insertion_coefficients
        )

        ax.scatter(
            crossing_x,
            crossing_y,
            color="black",
            s=65,
            zorder=5
        )

        ax.axvline(
            crossing_x,
            color="gray",
            linestyle="--",
            linewidth=1
        )

        print(
            f"\nПересечение графиков: "
            f"{crossing_x:.2f} элементов, "
            f"{crossing_y:.6f} мс"
        )

    else:
        print("\nПересечения на диапазоне 20–120 нет.")

    ax.set_xlim(20, 120)
    ax.set_xticks(range(20, 121, 10))

    legend = [
        Line2D(
            [0], [0],
            marker="o",
            color="none",
            markerfacecolor="royalblue",
            markersize=7,
            alpha=0.6,
            label="Вставками: эксперимент"
        ),
        Line2D(
            [0], [0],
            color="royalblue",
            linewidth=2.5,
            label="Вставками: МНК"
        ),
        Line2D(
            [0], [0],
            marker="s",
            color="none",
            markerfacecolor="crimson",
            markersize=7,
            alpha=0.6,
            label="Слиянием: эксперимент"
        ),
        Line2D(
            [0], [0],
            color="crimson",
            linewidth=2.5,
            label="Слиянием: МНК"
        )
    ]

    ax.legend(handles=legend)

    fig.savefig("crossing.png", dpi=300, bbox_inches="tight")
    plt.close(fig)


def draw_large():
    x = np.array(large_sizes)

    insertion = np.array([
        results[size]["insertion"] for size in large_sizes
    ])

    merge = np.array([
        results[size]["merge"] for size in large_sizes
    ])

    insertion_coefficients = fit_insertion(sizes, [
        results[size]["insertion"] for size in sizes
    ])

    merge_coefficients = fit_merge(sizes, [
        results[size]["merge"] for size in sizes
    ])

    line_x = np.linspace(100, 1000, 500)

    insertion_line = insertion_model(
        line_x,
        insertion_coefficients
    )

    merge_line = merge_model(
        line_x,
        merge_coefficients
    )

    fig, ax = setup_graph(
        "Сравнение алгоритмов на размерах от 100 до 1000"
    )

    ax.scatter(
        x,
        insertion,
        color="royalblue",
        marker="o",
        s=65,
        alpha=0.7
    )

    ax.scatter(
        x,
        merge,
        color="crimson",
        marker="s",
        s=65,
        alpha=0.7
    )

    ax.plot(
        line_x,
        insertion_line,
        color="royalblue",
        linewidth=2.5
    )

    ax.plot(
        line_x,
        merge_line,
        color="crimson",
        linewidth=2.5
    )

    ax.set_xlim(100, 1000)
    ax.set_xticks([100, 200, 300, 400, 500, 600, 700, 800, 900, 1000])

    legend = [
        Line2D(
            [0], [0],
            marker="o",
            color="none",
            markerfacecolor="royalblue",
            markersize=7,
            alpha=0.7,
            label="Вставками: эксперимент"
        ),
        Line2D(
            [0], [0],
            color="royalblue",
            linewidth=2.5,
            label="Вставками: МНК"
        ),
        Line2D(
            [0], [0],
            marker="s",
            color="none",
            markerfacecolor="crimson",
            markersize=7,
            alpha=0.7,
            label="Слиянием: эксперимент"
        ),
        Line2D(
            [0], [0],
            color="crimson",
            linewidth=2.5,
            label="Слиянием: МНК"
        )
    ]

    ax.legend(handles=legend)

    fig.savefig("large.png", dpi=300, bbox_inches="tight")
    plt.close(fig)


run_benchmark()

save_results()

x = np.array(sizes)

insertion = np.array([
    results[size]["insertion"] for size in sizes
])

merge = np.array([
    results[size]["merge"] for size in sizes
])

crossing_insertion = np.array([
    results[size]["insertion"] for size in crossing_sizes
])

crossing_merge = np.array([
    results[size]["merge"] for size in crossing_sizes
])

draw_insertion(x, insertion)
draw_merge(x, merge)

draw_comparison(
    x,
    insertion,
    merge,
    "Сравнение сортировки вставками и сортировки слиянием",
    "comparison.png"
)

draw_crossing(
    np.array(crossing_sizes),
    crossing_insertion,
    crossing_merge
)

draw_large()

print("\nВсе пять графиков построены.")
print("Результаты сохранены в benchmark_results.txt")

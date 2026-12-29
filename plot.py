import csv
import numpy as np
import matplotlib.pyplot as plt


def read_results():
    results = {}

    with open("benchmark_results.csv", "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            n = int(row["n"])

            if n not in results:
                results[n] = {
                    "insertion": [],
                    "merge": []
                }

            results[n]["insertion"].append(float(row["insertion_ms"]))
            results[n]["merge"].append(float(row["merge_ms"]))

    sizes = sorted(results)

    return {
        "n": np.array(sizes),
        "insertion_ms": np.array([
            np.mean(results[n]["insertion"]) for n in sizes
        ]),
        "merge_ms": np.array([
            np.mean(results[n]["merge"]) for n in sizes
        ])
    }


def fit_insertion(data):
    x = data["n"] / 1000
    y = data["insertion_ms"]

    return np.polyfit(x, y, 2)


def fit_merge(data):
    x = data["n"]
    y = data["merge_ms"]

    model = x * np.log2(x)
    matrix = np.column_stack((model, x, np.ones(len(x))))

    coefficients = np.linalg.lstsq(matrix, y, rcond=None)[0]

    if coefficients[0] < 0:
        matrix = np.column_stack((model, np.ones(len(x))))
        a, c = np.linalg.lstsq(matrix, y, rcond=None)[0]
        coefficients = np.array([a, 0, c])

    return coefficients


def insertion_model(x, coefficients):
    return (
        coefficients[0] * (x / 1000) ** 2
        + coefficients[1] * (x / 1000)
        + coefficients[2]
    )


def merge_model(x, coefficients):
    return (
        coefficients[0] * x * np.log2(x)
        + coefficients[1] * x
        + coefficients[2]
    )


def create_plot(data, coefficients, algorithm, filename):
    x = data["n"]
    y = data[algorithm + "_ms"]

    x_line = np.linspace(min(x), max(x), 500)

    if algorithm == "insertion":
        y_line = insertion_model(x_line, coefficients)
        title = "Insertion sort"
        color = "blue"
    else:
        y_line = merge_model(x_line, coefficients)
        title = "Merge sort"
        color = "crimson"

    plt.figure(figsize=(12, 6))

    plt.scatter(x, y, color=color, label="Измерения")
    plt.plot(x_line, y_line, color=color, label="Аппроксимация")

    plt.xlabel("Количество элементов")
    plt.ylabel("Время выполнения (мс)")
    plt.title(title)
    plt.grid(True, linestyle="--", alpha=0.5)
    plt.legend()
    plt.tight_layout()
    plt.savefig(filename, dpi=300)
    plt.close()


def draw_comparison(data, insertion_coefficients, merge_coefficients):
    x = data["n"]
    x_line = np.linspace(min(x), max(x), 500)

    plt.figure(figsize=(12, 6))

    plt.scatter(
        x,
        data["insertion_ms"],
        color="blue",
        label="Insertion sort"
    )

    plt.scatter(
        x,
        data["merge_ms"],
        color="crimson",
        marker="s",
        label="Merge sort"
    )

    plt.plot(
        x_line,
        insertion_model(x_line, insertion_coefficients),
        color="blue",
        label="Аппроксимация insertion sort"
    )

    plt.plot(
        x_line,
        merge_model(x_line, merge_coefficients),
        color="crimson",
        label="Аппроксимация merge sort"
    )

    plt.xlabel("Количество элементов")
    plt.ylabel("Время выполнения (мс)")
    plt.title("Сравнение алгоритмов сортировки")
    plt.grid(True, linestyle="--", alpha=0.5)
    plt.legend()
    plt.tight_layout()
    plt.savefig("comparison.png", dpi=300)
    plt.close()


def draw_crossing(data):
    mask = (data["n"] >= 2) & (data["n"] <= 120)

    small_data = {
        "n": data["n"][mask],
        "insertion_ms": data["insertion_ms"][mask],
        "merge_ms": data["merge_ms"][mask]
    }

    insertion_coefficients = fit_insertion(small_data)
    merge_coefficients = fit_merge(small_data)

    x_line = np.linspace(2, 120, 1000)

    insertion_y = insertion_model(x_line, insertion_coefficients)
    merge_y = merge_model(x_line, merge_coefficients)

    difference = insertion_y - merge_y
    crossings = np.where(np.diff(np.sign(difference)))[0]

    plt.figure(figsize=(12, 6))

    plt.scatter(
        small_data["n"],
        small_data["insertion_ms"],
        color="blue",
        label="Insertion sort"
    )

    plt.scatter(
        small_data["n"],
        small_data["merge_ms"],
        color="crimson",
        marker="s",
        label="Merge sort"
    )

    plt.plot(
        x_line,
        insertion_y,
        color="blue",
        label="Аппроксимация insertion"
    )

    plt.plot(
        x_line,
        merge_y,
        color="crimson",
        label="Аппроксимация merge"
    )

    if len(crossings) > 0:
        i = crossings[0]

        x1 = x_line[i]
        x2 = x_line[i + 1]
        y1 = difference[i]
        y2 = difference[i + 1]

        crossing_x = x1 - y1 * (x2 - x1) / (y2 - y1)
        crossing_y = insertion_model(
            crossing_x,
            insertion_coefficients
        )

        plt.scatter(crossing_x, crossing_y, color="black", zorder=5)
        plt.axvline(crossing_x, color="black", linestyle=":")

        print(
            f"Пересечение графиков: "
            f"n = {crossing_x:.2f}, время = {crossing_y:.4f} мс"
        )
    else:
        print("Пересечение графиков на участке 2–120 не найдено.")

    plt.xlim(2, 120)
    plt.xlabel("Количество элементов")
    plt.ylabel("Время выполнения (мс)")
    plt.title("Пересечение графиков сортировок")
    plt.grid(True, linestyle="--", alpha=0.5)
    plt.legend()
    plt.tight_layout()
    plt.savefig("crossing.png", dpi=300)
    plt.close()


def draw_comparison_small(data):
    mask = (data["n"] >= 2) & (data["n"] <= 500)

    small_data = {
        "n": data["n"][mask],
        "insertion_ms": data["insertion_ms"][mask],
        "merge_ms": data["merge_ms"][mask]
    }

    insertion_coefficients = fit_insertion(small_data)
    merge_coefficients = fit_merge(small_data)

    x = small_data["n"]
    x_line = np.linspace(2, 500, 500)

    plt.figure(figsize=(12, 6))

    plt.scatter(
        x,
        small_data["insertion_ms"],
        color="blue",
        label="Insertion sort"
    )

    plt.scatter(
        x,
        small_data["merge_ms"],
        color="crimson",
        marker="s",
        label="Merge sort"
    )

    plt.plot(
        x_line,
        insertion_model(x_line, insertion_coefficients),
        color="blue",
        label="Аппроксимация insertion sort"
    )

    plt.plot(
        x_line,
        merge_model(x_line, merge_coefficients),
        color="crimson",
        label="Аппроксимация merge sort"
    )

    plt.xlim(0, 500)
    plt.xlabel("Количество элементов")
    plt.ylabel("Время выполнения (мс)")
    plt.title("Сравнение сортировок на малых размерах")
    plt.grid(True, linestyle="--", alpha=0.5)
    plt.legend()
    plt.tight_layout()
    plt.savefig("comparison_small.png", dpi=300)
    plt.close()


data = read_results()

insertion_coefficients = fit_insertion(data)
merge_coefficients = fit_merge(data)

print("Коэффициенты Merge Sort:", merge_coefficients)

create_plot(data, insertion_coefficients, "insertion", "insertion.png")
create_plot(data, merge_coefficients, "merge", "merge.png")

draw_comparison(data, insertion_coefficients, merge_coefficients)
draw_crossing(data)
draw_comparison_small(data)

print("Все пять графиков успешно построены.")

import random


sizes = [
    10, 15, 20, 30, 40, 50, 70, 100,
    150, 200, 500, 1000, 2000, 3000, 4000, 5000
]

crossing_sizes = list(range(2, 121, 2))
large_sizes = [100, 500, 1000]

all_sizes = sorted(set(sizes + crossing_sizes + large_sizes))

cases = 5

generator = random.Random(42)

for size in all_sizes:
    for case in range(cases):
        numbers = list(range(1, size + 1))
        generator.shuffle(numbers)

        filename = f"data_{size}_{case}.txt"

        with open(filename, "w", encoding="utf-8") as file:
            file.write(" ".join(map(str, numbers)))

print("Тестовые данные успешно созданы.")

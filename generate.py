
import random
from pathlib import Path

folder = Path(__file__).resolve().parent

sizes = [
    5, 10, 15, 20, 30, 40, 50, 70, 100, 150, 200,
    500, 1000, 2000, 3000, 4000, 5000
]

rng = random.Random(42)

for size in sizes:
    numbers = list(range(1, size + 1))
    rng.shuffle(numbers)

    filename = folder / f"data_{size}.txt"

    with open(filename, "w", encoding="utf-8") as file:
        file.write(" ".join(map(str, numbers)))

print("Тестовые данные созданы.")

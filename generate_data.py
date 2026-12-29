
import random


sizes = sorted(set(
    [
        10, 15, 20, 30, 40, 50, 70, 100,
        150, 200, 500, 1000, 2000, 3000,
        4000, 5000
    ]
    + list(range(20, 121, 4))
    + [100, 500, 1000]
))

cases = 5

generator = random.Random(42)


for size in sizes:
    for case in range(cases):
        numbers = list(range(1, size + 1))
        generator.shuffle(numbers)

        filename = f"data_{size}_{case}.txt"

        with open(filename, "w") as file:
            file.write(" ".join(map(str, numbers)))

    print(f"Созданы 5 наборов для {size} элементов")


print("\nГенерация данных завершена.")
print(f"Количество размеров: {len(sizes)}")
print(f"Количество файлов: {len(sizes) * cases}")

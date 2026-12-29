#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <limits.h>
#include <locale.h>
#include "timer.h"
#include "stack.h"
#include "sort.h"

int ReadChoice() {
    char *buf;
    char *temp;
    int ch, choice, length = 0;

    buf = (char *)malloc(1);

    if (buf == NULL) {
        return -1;
    }

    while ((ch = fgetc(stdin)) != '\n' && ch != EOF) {
        temp = (char *)realloc(buf, length + 2);

        if (temp == NULL) {
            while ((ch = fgetc(stdin)) != '\n' && ch != EOF) {
            }

            free(buf);
            return -1;
        }

        buf = temp;
        buf[length] = (char)ch;
        length++;
    }

    if (length == 0 && ch == EOF) {
        free(buf);
        return 0;
    }

    buf[length] = '\0';

    if (length != 1 || buf[0] < '0' || buf[0] > '2') {
        free(buf);
        return -1;
    }

    choice = buf[0] - '0';

    free(buf);

    return choice;
}

int ReadSequence(FILE *stream, Elem **Top) {
    Elem *temp = NULL;
    Elem *old;
    int ch, sign, val, count = 0;
    unsigned long long number, limit;

    while (1) {
        ch = fgetc(stream);

        while (ch == ' ' || ch == '\t') {
            ch = fgetc(stream);
        }

        if (ch == '\n' || ch == EOF) {
            break;
        }

        sign = 1;

        if (ch == '-') {
            sign = -1;
            ch = fgetc(stream);
        } else if (ch == '+') {
            ch = fgetc(stream);
        }

        if (ch < '0' || ch > '9') {
            while (ch != '\n' && ch != EOF) {
                ch = fgetc(stream);
            }

            while (Pop(&temp, &val) == 1) {
            }

            return 1;
        }

        if (sign == -1) {
            limit = (unsigned long long)INT_MAX + 1;
        } else {
            limit = INT_MAX;
        }

        number = 0;

        while (ch >= '0' && ch <= '9') {
            if (number > (limit - (ch - '0')) / 10) {
                while (ch != '\n' && ch != EOF) {
                    ch = fgetc(stream);
                }

                while (Pop(&temp, &val) == 1) {
                }

                return 2;
            }

            number = number * 10 + (ch - '0');
            ch = fgetc(stream);
        }

        if (ch != ' ' && ch != '\t' && ch != '\n' && ch != EOF) {
            while (ch != '\n' && ch != EOF) {
                ch = fgetc(stream);
            }

            while (Pop(&temp, &val) == 1) {
            }

            return 1;
        }

        if (sign == -1) {
            if (number == (unsigned long long)INT_MAX + 1) {
                val = INT_MIN;
            } else {
                val = -(int)number;
            }
        } else {
            val = (int)number;
        }

        old = temp;
        Push(&temp, val);

        if (temp == old) {
            while (ch != '\n' && ch != EOF) {
                ch = fgetc(stream);
            }

            while (Pop(&temp, &val) == 1) {
            }

            return 1;
        }

        count++;

        if (ch == '\n' || ch == EOF) {
            break;
        }
    }

    if (count == 0) {
        return 1;
    }

    while (Pop(&temp, &val) == 1) {
        old = *Top;
        Push(Top, val);

        if (*Top == old) {
            while (Pop(&temp, &val) == 1) {
            }

            while (Pop(Top, &val) == 1) {
            }

            return 1;
        }
    }

    return 0;
}

char *StackToString(Elem **Top) {
    Elem *temp = NULL;
    Elem *old;
    char *result;
    int length = 1;
    int position = 0;
    int written;
    int val;
    int error = 0;

    while (Pop(Top, &val) == 1) {
        old = temp;
        Push(&temp, val);

        if (temp == old) {
            error = 1;
            break;
        }

        written = snprintf(NULL, 0, "%d ", val);

        if (written < 0 || length > INT_MAX - written) {
            error = 1;
        } else {
            length += written;
        }
    }

    while (Pop(&temp, &val) == 1) {
        old = *Top;
        Push(Top, val);

        if (*Top == old) {
            error = 1;
            break;
        }
    }

    if (error == 1) {
        return NULL;
    }

    result = (char *)malloc(length);

    if (result == NULL) {
        return NULL;
    }

    while (Pop(Top, &val) == 1) {
        written = snprintf(result + position, length - position, "%d ", val);

        if (written < 0) {
            error = 1;
        } else {
            position += written;
        }

        old = temp;
        Push(&temp, val);

        if (temp == old) {
            error = 1;
            break;
        }
    }

    while (Pop(&temp, &val) == 1) {
        old = *Top;
        Push(Top, val);

        if (*Top == old) {
            error = 1;
            break;
        }
    }

    if (error == 1) {
        free(result);
        return NULL;
    }

    if (position > 0) {
        result[position - 1] = '\0';
    } else {
        result[0] = '\0';
    }

    return result;
}

int ShowSavedFile(char *filename) {
    FILE *file;
    int ch;

    file = fopen(filename, "r");

    if (file == NULL) {
        printf("Не удалось открыть файл %s.\n", filename);
        return 1;
    }

    while ((ch = fgetc(file)) != EOF) {
        putchar(ch);
    }

    fclose(file);
    return 0;
}

int main(int argc, char *argv[]) {
    Elem *Top = NULL;
    char *original;
    char *sorted;
    FILE *file;
    int choice, result, val;
    double start, time;

    setlocale(LC_ALL, "Russian");

    if (argc > 1) {
        if (argc != 3 || strcmp(argv[1], "--file") != 0) {
            printf("Неверные аргументы командной строки.\n");
            return 1;
        }

        char *extension = strrchr(argv[2], '.');

        if (extension == NULL || strcmp(extension, ".txt") != 0) {
            printf("Файл должен иметь расширение .txt.\n");
            return 1;
        }

        return ShowSavedFile(argv[2]);
    }

    while (1) {
        printf("\n1. Сортировка вставками\n");
        printf("2. Сортировка слиянием\n");
        printf("0. Выход\n");
        printf("Выберите действие: ");

        choice = ReadChoice();

        if (choice == 0) {
            break;
        }

        if (choice == -1) {
            printf("Ошибка: неверный пункт меню.\n");
            continue;
        }

        printf("Введите последовательность целых чисел через пробел:\n");

        result = ReadSequence(stdin, &Top);

        if (result == 1) {
            printf("Ошибка ввода последовательности.\n");
            continue;
        }

        if (result == 2) {
            printf("Ошибка: переполнение типа int. Число выходит за допустимый диапазон.\n");
            continue;
        }

        original = StackToString(&Top);

        if (original == NULL) {
            printf("Ошибка выделения памяти.\n");

            while (Pop(&Top, &val) == 1) {
            }

            continue;
        }

        start = StartTimer();

        if (choice == 1) {
            SortInsertion(&Top);
        } else {
            MergeSort(&Top);
        }

        time = StopTimer(start);

        sorted = StackToString(&Top);

        if (sorted == NULL) {
            printf("Ошибка выделения памяти.\n");
            free(original);

            while (Pop(&Top, &val) == 1) {
            }

            continue;
        }

        printf("\nИсходная последовательность: %s\n", original);
        printf("Отсортированная последовательность: %s\n", sorted);
        printf("Время сортировки: %.4f мкс\n", time);

        file = fopen("result.txt", "w");

        if (file == NULL) {
            printf("Не удалось создать result.txt.\n");
        } else {
            fprintf(file, "Исходная последовательность: %s\n", original);
            fprintf(file, "Отсортированная последовательность: %s\n", sorted);

            if (fclose(file) != 0) {
                printf("Ошибка закрытия result.txt.\n");
            } else {
                printf("Результат сохранён в result.txt.\n");
            }
        }

        free(original);
        free(sorted);

        while (Pop(&Top, &val) == 1) {
        }
    }

    while (Pop(&Top, &val) == 1) {
    }

    return 0;
}
